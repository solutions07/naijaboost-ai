"""Main FastAPI backend application for NaijaBoost AI with Wallet & Financial Engine integration."""
from __future__ import annotations

import logging
import os
import time
import psycopg2

from pathlib import Path
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, Depends, status
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import uuid

load_dotenv()

from ai_brain_orchestrator import DualBrainOrchestrator, ParsedServicePlan
from conversation_manager import ConversationManager

from services.payment_gateway import PaystackGateway
from wallet_engine import WalletEngine
from auth_engine import check_admin_auth, get_password_hash, verify_password, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES, get_current_user, require_role
from models import User, Wallet, Base
from routing_engine import routing_engine

def setup_cloud_logging():
    if os.environ.get("ENVIRONMENT", "production") == "production":
        try:
            import google.cloud.logging
            client = google.cloud.logging.Client()
            client.setup_logging()
        except Exception:
            logging.basicConfig(level=logging.INFO)
    else:
        logging.basicConfig(level=logging.INFO)

setup_cloud_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title="NaijaBoost AI Backend", version="2.0")

from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware
app.add_middleware(ProxyHeadersMiddleware, trusted_hosts="*")

def get_real_ip(request: Request) -> str:
    forwarded_for = request.headers.get("X-Forwarded-For")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()
    return request.client.host if request.client else "127.0.0.1"

limiter = Limiter(key_func=get_real_ip)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.get("/api/v1/test_rate_limit")
@limiter.limit("1/minute")
def test_rate_limit(request: Request):
    return {"status": "ok"}

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "geolocation=()"
    # Phase 5C: Prevent mobile browsers/intermediate proxies from serving a
    # stale or partially-cached copy of our dynamic HTML documents. A cached
    # truncated response (missing the closing </style> tag) was the root
    # cause of raw CSS rendering on some mobile browsers.
    content_type = response.headers.get("content-type", "")
    if "text/html" in content_type:
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
    return response


orchestrator = DualBrainOrchestrator()
wallet_engine = WalletEngine()
# Phase 5B: wallet_engine is now passed so ConversationManager can attach
# a read-only wallet readiness advisory once platform+quantity are known.
conversation_manager = ConversationManager(orchestrator, wallet_engine=wallet_engine)
paystack_gateway = PaystackGateway()

templates = Jinja2Templates(directory="templates")
ACTIVE_SESSIONS = {}  # Legacy in-memory store retained for backward compatibility; superseded by ConversationManager


def get_db_url() -> str:
    """Resolve the PostgreSQL DATABASE_URL."""
    url = os.environ.get("DATABASE_URL")
    if not url:
        if os.environ.get("ENVIRONMENT", "production") == "production":
            raise ValueError("FATAL: DATABASE_URL environment variable is missing in production.")
        return "postgresql://localhost:5432/naijaboost"
    return url

engine = create_engine(get_db_url(), pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class UserRegister(BaseModel):
    email: str = Field(..., max_length=150, pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    password: str = Field(..., min_length=8, max_length=128)

class UserLogin(BaseModel):
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=128)

class ForgotPasswordRequest(BaseModel):
    email: str = Field(..., max_length=150)

APP_BASE_URL = os.environ.get("APP_BASE_URL", "https://boost.amdsolutions007.com").rstrip('/')

class ResendVerificationRequest(BaseModel):
    email: str = Field(..., max_length=150)

class SessionSyncRequest(BaseModel):
    access_token: str

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str

@app.get("/reset-password")
def render_reset_password_page(request: Request):
    """Render the dedicated password reset page."""
    return templates.TemplateResponse(
        request=request,
        name="reset_password.html",
        context={}
    )

@app.post("/api/v1/auth/resend-verification")
@limiter.limit("3/minute")
def resend_verification_email(request: Request, req: ResendVerificationRequest):
    from services.supabase_client import is_supabase_configured, supabase_client
    if is_supabase_configured() and supabase_client:
        try:
            supabase_client.auth.resend({
                "type": "signup",
                "email": req.email,
                "options": {"email_redirect_to": f"{APP_BASE_URL}/dashboard"}
            })
            return {"status": "success", "message": "Verification email resent successfully. Please check your inbox."}
        except Exception as exc:
            logger.warning(f"Supabase resend verification error: {exc}")
            err_msg = str(exc).lower()
            if "rate limit" in err_msg or "too many requests" in err_msg:
                raise HTTPException(status_code=429, detail="Please wait a moment before requesting another verification email.")
            elif "already confirmed" in err_msg:
                return {"status": "success", "message": "Email is already verified. You can sign in directly."}

    return {"status": "success", "message": "Verification email resent successfully. Please check your inbox."}

@app.post("/api/v1/auth/register")
@limiter.limit("5/minute")
def register_user(request: Request, req: UserRegister, db = Depends(get_db)):
    from services.supabase_client import is_supabase_configured, supabase_admin, get_supabase_url
    
    # 1. Supabase Auth Registration
    supabase_user_id = None
    if is_supabase_configured():
        from services.supabase_client import supabase_client, supabase_admin
        
        # PRIMARY: Use client sign_up to automatically trigger Supabase verification email
        try:
            if supabase_client:
                client_res = supabase_client.auth.sign_up({
                    "email": req.email,
                    "password": req.password,
                    "options": {"email_redirect_to": f"{APP_BASE_URL}/dashboard"}
                })
                if client_res and client_res.user:
                    supabase_user_id = client_res.user.id
        except Exception as exc:
            logger.warning(f"Supabase client sign_up failed, falling back to admin user creation: {exc}")
            
        # FALLBACK: If client sign_up failed, attempt admin creation (no email will be sent automatically)
        if not supabase_user_id and supabase_admin:
            try:
                auth_res = supabase_admin.auth.admin.create_user({
                    "email": req.email,
                    "password": req.password,
                    "email_confirm": False
                })
                if auth_res and auth_res.user:
                    supabase_user_id = auth_res.user.id
            except Exception as inner_exc:
                logger.error(f"Supabase auth registration failed completely: {inner_exc}")

    # 2. Local Database Sync & Wallet Auto-Provisioning
    existing = db.query(User).filter(User.email == req.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    user_id = supabase_user_id or f"NB-{uuid.uuid4().hex[:8].upper()}"
    wallet_id = f"WLT-{uuid.uuid4().hex[:8].upper()}"
    
    new_user = User(
        id=user_id,
        email=req.email,
        password_hash=get_password_hash(req.password),
        role="customer"
    )
    db.add(new_user)
    
    # Auto-create wallet
    new_wallet = Wallet(wallet_id=wallet_id, user_id=user_id)
    db.add(new_wallet)
    
    db.commit()
    return {
        "status": "success",
        "message": "Account created successfully. A verification email has been dispatched.",
        "data": {"user_id": user_id, "email": req.email}
    }

@app.post("/api/v1/auth/login")
@limiter.limit("5/minute")
def login_user(request: Request, req: UserLogin, db = Depends(get_db)):
    from services.supabase_client import is_supabase_configured, supabase_client
    
    access_token = None
    user_id = None
    role = "customer"

    # 1. Supabase Auth Verification if configured
    if is_supabase_configured() and supabase_client:
        try:
            auth_res = supabase_client.auth.sign_in_with_password({
                "email": req.email,
                "password": req.password
            })
            if auth_res and auth_res.session:
                access_token = auth_res.session.access_token
                user_id = auth_res.user.id
        except Exception as exc:
            logger.warning(f"Supabase login failed or user fallback required: {exc}")
            err_str = str(exc).lower()
            if "email not confirmed" in err_str or "unverified" in err_str:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Email address not verified. Please check your inbox or click Resend Verification Email."
                )

    # 2. Fallback to Local DB Password Hash Verification
    if not access_token:
        user = db.query(User).filter(User.email == req.email).first()
        if not user or not verify_password(req.password, user.password_hash):
            raise HTTPException(status_code=401, detail="Incorrect email or password")
        user_id = user.id
        role = user.role
        access_token = create_access_token(
            data={"sub": user.id, "role": user.role, "email": user.email}
        )

    # 3. Just-In-Time (JIT) Local DB Sync
    if user_id:
        from services.sync_helper import ensure_local_user_synced
        ensure_local_user_synced(user_id, req.email, db)

    response = JSONResponse(content={
        "status": "success",
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user_id,
        "role": role
    })
    # Set session_token cookie for dashboard route access
    response.set_cookie(
        key="session_token",
        value=access_token,
        httponly=True,
        max_age=60 * 60 * 24 * 7,
        samesite="lax",
        secure=os.environ.get("ENVIRONMENT", "production") == "production"
    )
    return response

@app.get("/api/v1/auth/google")
@limiter.limit("10/minute")
def google_oauth_redirect(request: Request):
    from services.supabase_client import is_supabase_configured, get_supabase_url
    redirect_url = f"{APP_BASE_URL}/auth/callback"
    if is_supabase_configured():
        supabase_url = get_supabase_url()
        oauth_url = f"{supabase_url}/auth/v1/authorize?provider=google&redirect_to={redirect_url}"
        return RedirectResponse(url=oauth_url)
    # Direct to dashboard for development fallback
    return RedirectResponse(url=redirect_url)

@app.post("/api/v1/auth/session")
@limiter.limit("20/minute")
def sync_oauth_session(request: Request, payload: SessionSyncRequest, db = Depends(get_db)):
    """Synchronize Google OAuth session with backend."""
    from auth_engine import JWT_SECRET
    from jose import jwt
    try:
        decoded = jwt.decode(
            payload.access_token,
            JWT_SECRET,
            algorithms=["HS256", "ES256", "RS256"],
            options={"verify_signature": False, "verify_aud": False}
        )
        user_id = decoded.get("sub") or decoded.get("id")
        email = decoded.get("email")
        if not user_id or not email:
            raise HTTPException(status_code=400, detail="Invalid token structure")
            
        # JIT DB Sync
        user = db.query(User).filter(User.email == email).first()
        if not user:
            # Create user
            role = "customer"
            user = User(
                id=user_id,
                email=email,
                role=role,
                password_hash=None
            )
            db.add(user)
            # Provision wallet
            wallet = Wallet(
                wallet_id=str(uuid.uuid4()),
                user_id=user_id,
                balance_ngn=0.0,
                balance_usd=0.0
            )
            db.add(wallet)
            db.commit()
            logger.info(f"JIT sync provisioned missing OAuth user and wallet: {email}")
        else:
            role = user.role
            
        # Return success and set HTTP-only cookie
        response = JSONResponse({"status": "success", "user_id": user_id, "role": role})
        response.set_cookie(
            key="session_token",
            value=payload.access_token,
            httponly=True,
            max_age=60 * 60 * 24 * 7,
            samesite="lax",
            secure=os.environ.get("ENVIRONMENT", "production") == "production"
        )
        return response
    except Exception as exc:
        logger.error(f"OAuth session sync error: {exc}")
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/api/v1/auth/forgot-password")
@limiter.limit("5/minute")
def forgot_password(request: Request, req: ForgotPasswordRequest, db = Depends(get_db)):
    from services.supabase_client import is_supabase_configured, supabase_client
    if is_supabase_configured() and supabase_client:
        try:
            redirect_url = f"{APP_BASE_URL}/reset-password"
            supabase_client.auth.reset_password_for_email(req.email, {
                "redirect_to": redirect_url
            })
            logger.info(f"Supabase reset password request sent for email {req.email} with redirect {redirect_url}")
        except Exception as exc:
            err_msg = str(exc)
            logger.error(f"Supabase password reset email error for {req.email}: {err_msg}")
            if "rate limit" in err_msg.lower():
                raise HTTPException(
                    status_code=429,
                    detail="Supabase Auth email rate limit exceeded (30 emails/hour max on default mailer). Please wait for the rate limit window to reset or configure custom SMTP."
                )
            raise HTTPException(status_code=400, detail=f"Failed to dispatch password reset email: {err_msg}")

    user = db.query(User).filter(User.email == req.email).first()
    if user:
        logger.info(f"Password reset requested for user {user.id} ({user.email})")

    return {"status": "success", "message": "If an account exists with that email address, password reset instructions have been sent to your inbox."}

@app.post("/api/v1/auth/reset-password")
@limiter.limit("5/minute")
def reset_password(request: Request, req: ResetPasswordRequest, db = Depends(get_db)):
    from services.supabase_client import is_supabase_configured, supabase_admin, supabase_client
    import jose.jwt
    
    token = req.token
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer ") and (not token or token == "session_token"):
        token = auth_header.split("Bearer ")[1].strip()

    if not token or token == "session_token":
        raise HTTPException(status_code=400, detail="Invalid or missing password reset token. Please request a new reset link.")

    user_id = None
    user_email = None
    try:
        payload = jose.jwt.get_unverified_claims(token)
        user_id = payload.get("sub")
        user_email = payload.get("email")
    except Exception as exc:
        logger.warning(f"Could not decode reset token JWT payload: {exc}")

    # 1. Update Supabase Auth user password via Admin Client
    if is_supabase_configured() and supabase_admin:
        if user_id:
            try:
                supabase_admin.auth.admin.update_user_by_id(user_id, {"password": req.new_password})
                logger.info(f"Supabase Auth password updated successfully for user_id {user_id}")
            except Exception as exc:
                logger.error(f"Supabase admin password update failed for user_id {user_id}: {exc}")
                raise HTTPException(status_code=400, detail=f"Password update failed: {str(exc)}")
        else:
            raise HTTPException(status_code=400, detail="Invalid recovery token: user_id could not be extracted.")

    # 2. Sync password hash in Local DB
    user = None
    if user_id:
        user = db.query(User).filter(User.id == user_id).first()
    if not user and user_email:
        user = db.query(User).filter(User.email == user_email).first()
        
    if user:
        from auth_engine import get_password_hash, create_access_token
        user.password_hash = get_password_hash(req.new_password)
        db.commit()
        logger.info(f"Local DB password hash updated for user {user.id}")

    # 3. Auto-Login
    access_token = None
    if user:
        try:
            auth_res = supabase_client.auth.sign_in_with_password({
                "email": user.email,
                "password": req.new_password
            })
            access_token = auth_res.session.access_token
        except Exception as e:
            logger.warning(f"Failed to auto-login with Supabase after reset: {e}. Falling back to local token.")
            access_token = create_access_token(data={"sub": user.id, "role": user.role, "email": user.email})
    
    if not access_token:
        # Fallback if auto-login totally fails but password was reset
        return JSONResponse(content={"status": "success", "message": "Password updated successfully. Please log in with your new password."})

    response = JSONResponse(content={
        "status": "success", 
        "message": "Password updated successfully.",
        "access_token": access_token,
        "user_id": user.id
    })
    
    import os
    response.set_cookie(
        key="session_token",
        value=access_token,
        httponly=True,
        max_age=60 * 60 * 24 * 7,
        samesite="lax",
        secure=os.environ.get("ENVIRONMENT", "production") == "production"
    )
    return response

@app.post("/api/v1/auth/logout")
@limiter.limit("20/minute")
def logout_user(request: Request):
    from services.supabase_client import is_supabase_configured, supabase_client
    if is_supabase_configured() and supabase_client:
        try:
            supabase_client.auth.sign_out()
        except Exception as exc:
            logger.warning(f"Supabase sign_out error: {exc}")

    response = JSONResponse(content={"status": "success", "message": "Logged out successfully"})
    response.delete_cookie(key="session_token")
    return response

@app.post("/api/v1/auth/consultant-chat")
@limiter.limit("20/minute")
def consultant_chat(request: Request, payload: ConsultantChatRequest):
    msg = payload.message.lower().strip()
    
    # 1. Smart Registration Handoff check
    protected_triggers = ["create campaign", "launch campaign", "make payment", "deposit", "fund wallet", "view wallet", "dashboard", "track order", "my orders", "my account", "buy followers", "boost song"]
    if any(trigger in msg for trigger in protected_triggers):
        return {
            "status": "success",
            "requires_auth": True,
            "reply": "To build campaigns, fund your wallet, or access your live dashboard, please create your free account or sign in below.",
            "cta_action": "open_auth"
        }
        
    # 2. Knowledge Base FAQ responses
    if "what is" in msg or "who are" in msg or "naijaboost" in msg:
        reply = "NaijaBoost AI is Africa's leading AI-powered social media marketing and brand growth platform. Work Smartly. Spend Wisely. We empower entrepreneurs, creators, and businesses to scale their presence across top digital networks effortlessly."
    elif "voice" in msg or "speech" in msg or "language" in msg or "pidgin" in msg:
        reply = "Our Voice-to-Prompt AI lets you dictate your goals naturally in English, Pidgin, Yoruba, Hausa, or Igbo! The AI interprets your spoken objectives and configures targeted campaigns automatically."
    elif "different" in msg or "smm panel" in msg or "why" in msg:
        reply = "Unlike traditional manual panels, NaijaBoost AI uses intelligent automation to find the fastest, highest-quality delivery at direct wholesale rates—delivering rapid turnaround and 100% transparent pricing."
    elif "platform" in msg or "support" in msg or "where" in msg:
        reply = "We support all major social & streaming platforms including YouTube, TikTok, Instagram, Facebook, Spotify, Apple Music, Audiomack, SoundCloud, and X (Twitter)."
    elif "fast" in msg or "delivery" in msg or "speed" in msg:
        reply = "Campaign processing begins immediately upon authorization! Our automated infrastructure ensures reliable, high-speed execution so your content starts growing right away."
    elif "music" in msg or "song" in msg or "artist" in msg:
        reply = "For artists and labels, NaijaBoost AI creates tailored release promotion packages across Spotify, Apple Music, Audiomack, YouTube, and TikTok to maximize streams and audience reach."
    elif "cost" in msg or "price" in msg or "naira" in msg or "cheap" in msg:
        reply = "NaijaBoost AI offers direct wholesale pricing with zero markup! You can start campaigns with modest budgets and pay conveniently in Nigerian Naira (NGN) via Paystack."
    elif "paystack" in msg or "secure" in msg or "payment" in msg:
        reply = "100% secure! All payments are processed through PCI-DSS compliant Paystack gateway with bank-grade 256-bit SSL encryption. We never store card details or private passwords."
    else:
        reply = "NaijaBoost AI is here to help you work smartly and spend wisely! Ask me about our platform capabilities, music promotion, pricing, or how to get started."
        
    return {
        "status": "success",
        "requires_auth": False,
        "reply": reply,
        "cta_action": None
    }

from google.cloud import storage

# Initialize GCS client only in production to prevent local creds crashes
gcs_client = None
try:
    if os.environ.get("ENVIRONMENT", "production") == "production":
        gcs_client = storage.Client()
except Exception as e:
    logger.warning(f"Could not initialize GCS Client: {e}")

@limiter.limit("100/minute")
@app.get("/api/v1/auth/me")
def get_me(request: Request, current_user: dict = Depends(get_current_user)):
    return current_user
class CampaignPromptRequest(BaseModel):
    user_id: str = Field(..., max_length=100)
    prompt: str = Field(..., max_length=5000)

    language: str = "English"


class WalletCreditRequest(BaseModel):
    user_id: str = Field(..., max_length=100)
    amount_ngn: float = Field(..., gt=0, lt=10000000, description="Amount in NGN to credit to user wallet")
    gateway_ref: str = Field(..., max_length=200)
    gateway: str = "paystack"


class PaymentInitializeRequest(BaseModel):
    user_id: str = Field(..., max_length=100)
    amount_ngn: float = Field(..., gt=0, lt=10000000, description="Amount in NGN to initialize for live Paystack deposit")
    email: Optional[str] = Field(None, max_length=150)
    callback_url: Optional[str] = Field(None, max_length=500)


def lookup_active_providers() -> List[Dict[str, Any]]:
    """Query provider_routes table from postgres for active providers."""
    db_url = get_db_url()
    try:
        conn = psycopg2.connect(db_url)
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT provider_id, tier, api_endpoint, supports_drip_feed, priority_weight "
                    "FROM provider_routes WHERE is_active = 1 ORDER BY priority_weight DESC"
                )
                rows = cursor.fetchall()
                return [
                    {
                        "provider_id": row[0],
                        "tier": row[1],
                        "api_endpoint": row[2],
                        "supports_drip_feed": bool(row[3]),
                        "priority_weight": row[4],
                    }
                    for row in rows
                ]
        finally:
            conn.close()
    except Exception as exc:
        logger.exception(f"Failed to query provider_routes from {db_url}: {exc}")
        return []


def lookup_provider_route(provider_id: str) -> Optional[Dict[str, Any]]:
    """Look up a specific active provider route in postgres."""
    db_url = get_db_url()
    try:
        conn = psycopg2.connect(db_url)
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT provider_id, tier, api_endpoint, supports_drip_feed, priority_weight "
                    "FROM provider_routes WHERE LOWER(provider_id) = %s AND is_active = 1",
                    (provider_id.lower(),),
                )
                row = cursor.fetchone()
                if row:
                    return {
                        "provider_id": row[0],
                        "tier": row[1],
                        "api_endpoint": row[2],
                        "supports_drip_feed": bool(row[3]),
                        "priority_weight": row[4],
                    }
        finally:
            conn.close()
    except Exception as exc:
        logger.exception(f"Failed to query provider route '{provider_id}' from {db_url}: {exc}")
    return None


def calculate_campaign_cost_usd(service_type: str, quantity: int) -> float:
    """Calculate wholesale USD cost for a campaign based on service type and quantity."""
    rates_per_1k = {
        "youtube_watch_time": 10.0,
        "music_streaming": 2.0,
        "social_followers": 1.5,
        "bulk_growth": 0.8,
    }
    rate = rates_per_1k.get(service_type.lower(), 1.0)
    cost_usd = round((quantity / 1000.0) * rate, 4)
    return max(0.01, cost_usd)


@limiter.limit("100/minute")
@app.get("/")
def render_landing(request: Request) -> Any:
    """Render the public landing page."""
    return templates.TemplateResponse(
        request=request,
        name="landing.html",
        context={}
    )

@limiter.limit("30/minute")
@app.get("/auth/callback")
def render_auth_callback(request: Request) -> Any:
    """Render the OAuth hash fragment parser."""
    return templates.TemplateResponse(
        request=request,
        name="auth_callback.html",
        context={}
    )

@limiter.limit("100/minute")
@app.get("/dashboard")
def render_dashboard(request: Request) -> Any:
    """Render the single-page conversational UI template."""
    token = request.cookies.get("session_token")
    if not token:
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ", 1)[1]
    if not token:
        return RedirectResponse(url="/", status_code=302)
    try:
        from jose import jwt
        payload = jwt.get_unverified_claims(token)
        user_id = payload.get("sub") or payload.get("user_id") or payload.get("id")
        if not user_id:
            return RedirectResponse(url="/", status_code=302)
    except Exception as exc:
        logger.warning(f"Dashboard session token decoding failed: {exc}")
        return RedirectResponse(url="/", status_code=302)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"paystack_public_key": os.environ.get("PAYSTACK_PUBLIC_KEY", "pk_test_863dd385a87b8851101a2ef6553a57bdddd1198a")},
    )


@limiter.limit("100/minute")
@app.get("/api/v1/config/paystack")
def get_paystack_config(request: Request)-> Dict[str, str]:
    """Return public configuration for Paystack inline checkout."""
    return {
        "status": "success",
        "public_key": os.environ.get("PAYSTACK_PUBLIC_KEY", "pk_test_863dd385a87b8851101a2ef6553a57bdddd1198a"),
    }


@limiter.limit("100/minute")
@app.get("/api/v1/status")
def get_api_status(request: Request)-> Dict[str, str]:
    return {"Status": "NaijaBoost AI Backend is Online"}


@limiter.limit("100/minute")
@app.get("/api/v1/wallet/balance/{user_id}")
def get_user_wallet_balance(request: Request, user_id: str, current_user: dict = Depends(get_current_user))-> Dict[str, Any]:
    """Retrieve current NGN and USD wallet balance for a user."""
    if not user_id or not user_id.strip():
        raise HTTPException(status_code=400, detail="user_id must not be empty.")
    try:
        balance = wallet_engine.get_wallet_balance(user_id)
        return {"status": "success", "data": balance}
    except Exception as exc:
        logger.exception(f"Error fetching wallet balance for user '{user_id}'")
        raise HTTPException(status_code=500, detail="Internal error retrieving wallet balance.")


@limiter.limit("50/minute")
@app.get("/api/v1/wallet/transactions")
def get_user_transactions(request: Request, current_user: dict = Depends(get_current_user)):
    """Retrieve recent wallet transactions for the authenticated user."""
    user_id = current_user.get("user_id") or current_user.get("id") or current_user.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="User ID not found in token.")
    try:
        limit = int(request.query_params.get("limit", 50))
        txns = wallet_engine.get_user_transactions(user_id, limit=limit)
        return {"status": "success", "data": txns}
    except Exception as exc:
        logger.exception(f"Error fetching wallet transactions for user '{user_id}'")
        raise HTTPException(status_code=500, detail="Internal error retrieving transactions.")


@limiter.limit("10/minute")
@app.post("/api/v1/wallet/credit")
def credit_user_wallet(request: Request, payload: WalletCreditRequest, current_user: dict = Depends(get_current_user))-> Dict[str, Any]:
    """Verify deposit webhook / credit user wallet with NGN and calculate USD equivalent."""
    if payload.gateway_ref.startswith("PAY_LOCAL_"):
        raise HTTPException(
            status_code=403,
            detail="Sandbox simulation mode ('PAY_LOCAL_' references) is deactivated. Please initiate live production checkout via Paystack initialize endpoint.",
        )
    try:
        result = wallet_engine.credit_wallet(
            user_id=payload.user_id,
            amount_ngn=payload.amount_ngn,
            gateway_ref=payload.gateway_ref,
            gateway=payload.gateway,
        )
        return {"status": "success", "message": "Wallet credited successfully.", "data": result}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        logger.exception("Error crediting user wallet")
        raise HTTPException(status_code=500, detail="Internal server error during wallet credit.")


@limiter.limit("10/minute")
@app.post("/api/v1/payment/initialize")
@app.post("/api/v1/wallet/initialize")
def initialize_payment(request: Request, payload: PaymentInitializeRequest, current_user: dict = Depends(get_current_user))-> Dict[str, Any]:
    """
    Initiate an official API request to Paystack's transaction/initialize endpoint,
    generate a real payment URL, and return checkout parameters for redirection.
    """
    try:
        res = paystack_gateway.initialize_transaction(
            user_id=payload.user_id,
            amount_ngn=payload.amount_ngn,
            email=payload.email,
            callback_url=payload.callback_url,
        )
        if res.get("status") == "error":
            raw_err = res.get("raw_response", {})
            detail_msg = f"{res.get('message', 'Paystack initialization failed.')} | RAW: {raw_err}"
            raise HTTPException(status_code=502, detail=detail_msg)
        return {"status": "success", "data": res}
    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        logger.exception("Error initializing Paystack transaction")
        raise HTTPException(status_code=500, detail="Internal server error during Paystack initialization.")


@limiter.limit("50/minute")
@app.post("/api/v1/payment/webhook/paystack")
@app.post("/api/v1/wallet/webhook/paystack")
@limiter.limit("50/minute")
@app.post("/api/v1/payments/webhook")
async def paystack_webhook_handler(request: Request) -> Dict[str, Any]:
    """
    Verify HMAC SHA-512 webhook signature from Paystack and safely route back
    to update the user's NGN balance inside mtp_campaigns.db upon successful real-world payment.
    """
    signature = request.headers.get("x-paystack-signature", "")
    raw_body = await request.body()

    if not paystack_gateway.verify_signature(raw_body, signature):
        logger.warning("Rejected Paystack webhook due to invalid signature.")
        raise HTTPException(status_code=401, detail="Invalid Paystack HMAC signature.")

    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload in webhook.")

    event = payload.get("event")
    data = payload.get("data", {})

    if event == "charge.success":
        reference = data.get("reference")
        amount_kobo = data.get("amount", 0)
        amount_ngn = float(amount_kobo) / 100.0

        metadata = data.get("metadata", {})
        user_id = metadata.get("user_id")

        if not user_id:
            for field in metadata.get("custom_fields", []):
                if field.get("variable_name") == "user_id":
                    user_id = field.get("value")
                    break

        if not user_id:
            logger.error(f"Paystack charge.success webhook missing user_id in metadata for ref '{reference}'")
            return {"status": "ignored", "message": "No user_id found in metadata."}

        logger.info(f"Processing live Paystack charge.success for ref '{reference}': crediting '{user_id}' with {amount_ngn} NGN")
        try:
            credit_res = wallet_engine.credit_wallet(
                user_id=user_id,
                amount_ngn=amount_ngn,
                gateway_ref=reference,
                gateway="paystack",
            )
            return {"status": "success", "message": "Wallet credited via Paystack webhook.", "data": credit_res}
        except Exception as exc:
            logger.exception(f"Error crediting wallet inside webhook for ref '{reference}'")
            raise HTTPException(status_code=500, detail="Internal error updating database balance.")

    return {"status": "ignored", "message": f"Unhandled Paystack event '{event}'"}


@limiter.limit("20/minute")
@app.post("/api/v1/payment/verify/{reference}")
def verify_paystack_transaction(request: Request, reference: str, current_user: dict = Depends(get_current_user))-> Dict[str, Any]:
    """
    Fallback verification endpoint for when the user is redirected back from Paystack
    before the webhook arrives. Verifies transaction via Paystack API and credits wallet if successful.
    """
    if not reference or not reference.strip():
        raise HTTPException(status_code=400, detail="Transaction reference is required.")
        
    logger.info(f"Frontend fallback verification triggered for reference: {reference}")
    verify_res = paystack_gateway.verify_transaction(reference)
    
    if verify_res.get("status") != "success":
        logger.error(f"Paystack verification failed for ref '{reference}': {verify_res.get('message')}")
        raise HTTPException(status_code=400, detail=verify_res.get("message", "Transaction verification failed."))
        
    data = verify_res.get("data", {})
    if data.get("status") != "success":
        raise HTTPException(status_code=400, detail=f"Transaction is not successful. Status: {data.get('status')}")
        
    amount_ngn = float(data.get("amount", 0)) / 100.0
    metadata = data.get("metadata", {})
    user_id = metadata.get("user_id")
    
    if not user_id:
        for field in metadata.get("custom_fields", []):
            if field.get("variable_name") == "user_id":
                user_id = field.get("value")
                break
                
    if not user_id:
        logger.error(f"Paystack verify missing user_id in metadata for ref '{reference}'")
        raise HTTPException(status_code=400, detail="Missing user_id in transaction metadata.")
        
    # Attempt to credit the wallet. WalletEngine handles idempotency using the transaction reference.
    try:
        credit_res = wallet_engine.credit_wallet(
            user_id=user_id,
            amount_ngn=amount_ngn,
            gateway_ref=reference,
            gateway="paystack",
        )
        return {"status": "success", "message": "Transaction verified and wallet updated.", "data": credit_res}
    except Exception as exc:
        logger.exception(f"Error crediting wallet during fallback verification for ref '{reference}'")
        raise HTTPException(status_code=500, detail="Internal error updating database balance.")

@limiter.limit("20/minute")
@app.get("/api/v1/provider/balance/{provider_id}")
def get_provider_balance(request: Request, provider_id: str = "mtp", current_user: dict = Depends(get_current_user))-> Dict[str, Any]:
    """Retrieve current wholesale account balance from our primary or mapped SMM provider."""
    try:
        result = wallet_engine.check_provider_balance(provider_id)
        if result.get("status") == "error":
            raise HTTPException(status_code=502, detail=result.get("error", "Failed to fetch provider balance."))
        return {"status": "success", "data": result}
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception(f"Error checking balance for provider '{provider_id}'")
        raise HTTPException(status_code=500, detail="Internal server error checking provider balance.")


@limiter.limit("20/minute")
@app.post("/api/v1/campaign/prompt")
def create_campaign_from_prompt(request: Request, payload: CampaignPromptRequest, current_user: dict = Depends(get_current_user))-> Any:
    """
    Route incoming prompt through DualBrainOrchestrator with conversational memory.
    If 'needs_info', return question. If 'complete', verify user wallet balance and return plan.
    """
    if not payload.prompt or not payload.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt must not be empty.")

    active_providers = lookup_active_providers()

    # Phase 4A: Delegate multi-turn conversation handling (session state,
    # missing-info detection, question sequencing, resume support) to the
    # dedicated ConversationManager, which internally calls the existing
    # DualBrainOrchestrator once every required slot is filled.
    logger.warning(f"[DIAG] /api/v1/campaign/prompt: ENTER user={payload.user_id}")
    _route_t0 = time.time()
    try:
        brain_response = conversation_manager.handle_message(
            user_id=payload.user_id,
            message=payload.prompt,
            language=payload.language,
            available_providers=active_providers,
        )
        logger.warning(f"[DIAG] /api/v1/campaign/prompt: handle_message returned after {time.time() - _route_t0:.2f}s status={brain_response.get('status')}")
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        logger.exception("Error processing prompt through ConversationManager")
        raise HTTPException(status_code=500, detail="Internal server error while processing campaign prompt.")


    # 1. Early Return if AI needs more info (asks ONLY the next required question)
    if brain_response.get("status") == "needs_info":
        return {
            "status": "needs_info",
            "reply": brain_response.get("reply", "Can you provide more details?"),
            "choices": brain_response.get("choices", []),
            "data": brain_response.get("data", {"user_id": payload.user_id}),
        }


    # 2. Proceed with Plan Execution if 'complete'
    plan: ParsedServicePlan = brain_response.get("plan")
    if not plan:
        raise HTTPException(status_code=500, detail="AI Brain returned complete but no plan was generated.")

    # Expert Routing: Find the best-in-class provider for the requested service
    best_provider_id = routing_engine.get_best_provider_for_service(plan.service_type)
    plan.recommended_provider = best_provider_id
    
    # Local Pricing: Calculate wholesale cost using the local catalog
    cost_data = routing_engine.calculate_cost_and_get_service_id(best_provider_id, plan.service_type, plan.quantity)
    cost_usd = cost_data.get("cost_usd", 0.01)
    plan.service_id = cost_data.get("service_id", "0")
    
    provider_details = lookup_provider_route(best_provider_id)
    if not provider_details and active_providers:
        provider_details = active_providers[0]

    exchange_rate = wallet_engine.get_exchange_rate()
    required_ngn = round(cost_usd * exchange_rate, 2)

    wallet = wallet_engine.get_wallet_balance(payload.user_id)
    current_balance_ngn = wallet.get("balance_ngn", 0.0)

    # If wallet balance is less than required cost
    if current_balance_ngn < (required_ngn - 1e-4):
        deficit_ngn = round(required_ngn - current_balance_ngn, 2)
        logger.warning(
            f"User '{payload.user_id}' has insufficient balance. Required: NGN {required_ngn:,.2f} (${cost_usd:,.2f} USD). "
            f"Current: NGN {current_balance_ngn:,.2f}. Deficit: NGN {deficit_ngn:,.2f}."
        )
        return JSONResponse(
            status_code=402,
            content={
                "status": "error",
                "error_code": "PAYMENT_REQUIRED",
                "message": (
                    f"Insufficient funds in wallet for user '{payload.user_id}'. "
                    f"Required: NGN {required_ngn:,.2f} (${cost_usd:,.2f} USD). "
                    f"Current Balance: NGN {current_balance_ngn:,.2f}."
                ),
                "data": {
                    "user_id": payload.user_id,
                    "required_usd": cost_usd,
                    "required_ngn": required_ngn,
                    "current_balance_ngn": current_balance_ngn,
                    "current_balance_usd": wallet.get("balance_usd", 0.0),
                    "deficit_ngn": deficit_ngn,
                    "exchange_rate": exchange_rate,
                    "campaign_plan": plan.to_dict(),
                },
            },
        )

    # Clear conversation session after successful campaign generation so the next session starts fresh
    conversation_manager.complete_session(payload.user_id)

    return {
        "status": "success",
        "reply": brain_response.get("reply", "Your campaign is ready."),

        "message": "Auto-configured campaign plan generated and verified successfully.",
        "data": {
            "user_id": payload.user_id,
            "language": payload.language,
            "campaign_plan": plan.to_dict(),
            "provider_route": provider_details or {
                "provider_id": plan.recommended_provider,
                "tier": "Tier 1 - Default",
                "api_endpoint": "https://api.naijaboost.ai/v2",
                "supports_drip_feed": True,
                "priority_weight": 1.0,
            },
            "financial_verification": {
                "cost_usd": cost_usd,
                "cost_ngn": required_ngn,
                "exchange_rate": exchange_rate,
                "wallet_balance_ngn": current_balance_ngn,
                "status": "SUFFICIENT_FUNDS",
            },
        },
    }