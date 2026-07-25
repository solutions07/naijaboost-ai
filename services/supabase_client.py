"""
Dedicated Supabase Client Service for NaijaBoost AI.
"""
from __future__ import annotations

import logging
import os
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_ANON_KEY = os.environ.get("SUPABASE_ANON_KEY", "")
SUPABASE_SERVICE_ROLE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")

supabase_client: Any = None
supabase_admin: Any = None

def get_supabase_url() -> str:
    return os.environ.get("SUPABASE_URL", "")

def get_supabase_anon_key() -> str:
    return os.environ.get("SUPABASE_ANON_KEY") or os.environ.get("SUPABASE_PUBLISHABLE_KEY") or ""

def get_supabase_service_role_key() -> str:
    return os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")

def is_supabase_configured() -> bool:
    return bool(get_supabase_url() and get_supabase_anon_key())

def init_supabase():
    global supabase_client, supabase_admin
    url = get_supabase_url()
    anon_key = get_supabase_anon_key()
    service_key = get_supabase_service_role_key()

    if not url or not anon_key:
        logger.warning("Supabase environment variables missing (SUPABASE_URL / SUPABASE_ANON_KEY). Running in local fallback mode.")
        return None

    try:
        from supabase import create_client
        supabase_client = create_client(url, anon_key)
        if service_key:
            supabase_admin = create_client(url, service_key)
        else:
            supabase_admin = supabase_client
        logger.info("Successfully initialized dedicated NaijaBoost AI Supabase client.")
    except Exception as exc:
        logger.warning(f"Failed to initialize Supabase SDK client: {exc}")
        supabase_client = None
        supabase_admin = None

init_supabase()
