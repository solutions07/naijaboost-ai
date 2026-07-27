import os
import sys
from dotenv import load_dotenv

load_dotenv()

def main():
    from services.supabase_client import supabase_client
    if not supabase_client:
        print("No supabase client")
        sys.exit(1)
    
    # Try to sign up a dummy user to get a token
    try:
        res = supabase_client.auth.sign_up({
            "email": "test_decode_123@naijaboost.ai",
            "password": "Password123!"
        })
        token = res.session.access_token
        print("Got token!")
        
        # Now try to decode it exactly as render_dashboard does
        from auth_engine import JWT_SECRET
        from jose import jwt
        
        try:
            payload = jwt.decode(
                token,
                JWT_SECRET,
                algorithms=["HS256", "ES256", "RS256"],
                options={"verify_signature": False, "verify_aud": False}
            )
            print("Successfully decoded payload:", payload)
        except Exception as e:
            print("DECODE ERROR:", type(e).__name__, str(e))
            
    except Exception as e:
        print("Error:", e)

if __name__ == '__main__':
    main()
