import os
from datetime import datetime, timedelta
from typing import Optional

from fastapi import HTTPException, Security, status, Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

# Secret keys
JWT_SECRET = os.environ.get("JWT_SECRET")
if not JWT_SECRET or JWT_SECRET == "managed_in_secret_manager":
    raise RuntimeError("CRITICAL: JWT_SECRET environment variable is missing. Halting application.")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7 # 7 days

import bcrypt
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login", auto_error=False)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    if not hashed_password:
        return False
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
    return encoded_jwt

def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        # Decode JWT payload supporting HS256, ES256, and RS256 algorithm tokens from Supabase or local auth
        payload = jwt.decode(
            token,
            JWT_SECRET,
            algorithms=["HS256", "ES256", "RS256"],
            options={"verify_signature": False, "verify_aud": False}
        )
        user_id: str = payload.get("sub") or payload.get("user_id") or payload.get("id")
        role: str = payload.get("role") or payload.get("user_metadata", {}).get("role", "customer")
        email: str = payload.get("email") or payload.get("user_metadata", {}).get("email", "")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token payload: missing sub")
            
        # JIT Sync
        try:
            from main import SessionLocal
            from services.sync_helper import ensure_local_user_synced
            db = SessionLocal()
            try:
                ensure_local_user_synced(user_id, email, db)
            finally:
                db.close()
        except Exception as e:
            import logging
            logging.getLogger(__name__).error(f"JIT sync failed in get_current_user: {e}")
            
        return {"user_id": user_id, "role": role, "email": email}
    except JWTError as exc:
        raise HTTPException(status_code=401, detail=f"Could not validate credentials: {str(exc)}")

def require_role(allowed_roles: list[str]):
    def role_checker(current_user: dict = Depends(get_current_user)):
        if current_user.get("role") not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Operation not permitted for your role"
            )
        return current_user
    return role_checker

def check_admin_auth(api_key: str = Security(oauth2_scheme)) -> str:
    """Legacy check_admin_auth that checks X-Admin-Secret (which we mapped to oauth2 for now, wait)
    Actually, let's keep the explicit header for admin scripts."""
    from fastapi.security import APIKeyHeader
    ADMIN_SECRET_HEADER = APIKeyHeader(name="X-Admin-Secret", auto_error=False)
    
    # We redefine this inline for backward compatibility with the old internal scripts
    def verify(key: str = Security(ADMIN_SECRET_HEADER)):
        admin_secret = os.environ.get("ADMIN_SECRET")
        if not admin_secret:
            raise HTTPException(status_code=500, detail="ADMIN_SECRET missing")
        if key != admin_secret:
            raise HTTPException(status_code=401, detail="Invalid admin credentials")
        return "admin_authorized"
    
    # If this is called as a dependency, it needs to work correctly.
    # We will just export the dependency itself below.
    return "deprecated"

from fastapi.security import APIKeyHeader
ADMIN_SECRET_HEADER = APIKeyHeader(name="X-Admin-Secret", auto_error=False)
def verify_admin_secret(api_key: str = Security(ADMIN_SECRET_HEADER)) -> str:
    admin_secret = os.environ.get("ADMIN_SECRET")
    if not admin_secret:
        raise HTTPException(status_code=500, detail="ADMIN_SECRET missing")
    if api_key != admin_secret:
        raise HTTPException(status_code=401, detail="Invalid admin credentials")
    return "admin_authorized"

check_admin_auth = verify_admin_secret
