import os
import sys
from dotenv import load_dotenv

load_dotenv()

from services.supabase_client import supabase_admin, supabase_client

email = "test_verify_3@naijaboost.ai"
password = "TestPassword123!"

try:
    print("Testing admin.create_user...")
    auth_res = supabase_admin.auth.admin.create_user({
        "email": email,
        "password": password,
        "email_confirm": False
    })
    print(f"Created user: {auth_res.user.id}")
    
    print("Testing client.auth.resend...")
    resend_res = supabase_client.auth.resend({
        "type": "signup",
        "email": email
    })
    print(f"Resend response: {resend_res}")
    
    # Try deleting the user to clean up
    supabase_admin.auth.admin.delete_user(auth_res.user.id)
except Exception as e:
    print(f"Error: {e}")

