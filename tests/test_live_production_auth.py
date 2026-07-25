import requests
import uuid
import sys

BASE_URL = "https://boost.amdsolutions007.com"
print(f"=== Starting Live Production Auth Verification on {BASE_URL} ===")

session = requests.Session()

# 1. Test Google OAuth Redirect Endpoint
print("\n--- 1. Testing Google OAuth Redirect Endpoint ---")
try:
    resp = session.get(f"{BASE_URL}/api/v1/auth/google", allow_redirects=False)
    print(f"GET /api/v1/auth/google -> Status: {resp.status_code}")
    location = resp.headers.get("Location", "")
    print(f"Redirect Location: {location}")
    if resp.status_code in [302, 307] and ("supabase" in location or "google" in location or "dashboard" in location):
        print("✅ Google OAuth redirect endpoint working correctly.")
    else:
        print(f"⚠️ Google OAuth redirect returned status {resp.status_code}, location: {location}")
except Exception as e:
    print(f"❌ Google OAuth endpoint failed: {e}")

# 2. Test User Registration
test_id = uuid.uuid4().hex[:8]
test_email = f"prod_test_{test_id}@naijaboost.ai"
test_password = "SecurePassword123!"

print(f"\n--- 2. Testing User Registration for {test_email} ---")
try:
    resp = session.post(
        f"{BASE_URL}/api/v1/auth/register",
        json={"email": test_email, "password": test_password}
    )
    print(f"POST /api/v1/auth/register -> Status: {resp.status_code}, Body: {resp.text}")
    if resp.status_code == 200 and ("success" in resp.text.lower() or "user_id" in resp.text):
        print("✅ User Registration & Profile Trigger working correctly.")
    else:
        print(f"❌ Registration failed with status {resp.status_code}")
except Exception as e:
    print(f"❌ User Registration request failed: {e}")

# 3. Test Unverified Email Login Lockout Enforcement
print(f"\n--- 3. Testing Unverified Email Login Lockout Enforcement ---")
try:
    unverified_resp = session.post(
        f"{BASE_URL}/api/v1/auth/login",
        json={"email": test_email, "password": test_password}
    )
    print(f"POST /api/v1/auth/login (Unverified) -> Status: {unverified_resp.status_code}, Detail: {unverified_resp.text}")
    if unverified_resp.status_code in [403, 401]:
        print("✅ Security Enforcement Verified: Unverified email login correctly blocked with HTTP 403/401.")
    else:
        print(f"⚠️ Unverified email returned status {unverified_resp.status_code}")
except Exception as e:
    print(f"❌ Unverified email test failed: {e}")

# 4. Test Resend Verification Email Endpoint
print(f"\n--- 4. Testing Resend Verification Email Endpoint ---")
try:
    resend_resp = session.post(
        f"{BASE_URL}/api/v1/auth/resend-verification",
        json={"email": test_email}
    )
    print(f"POST /api/v1/auth/resend-verification -> Status: {resend_resp.status_code}, Body: {resend_resp.text}")
    if resend_resp.status_code in [200, 429]:
        print("✅ Resend Verification Email endpoint working correctly.")
    else:
        print(f"❌ Resend verification failed with status {resend_resp.status_code}")
except Exception as e:
    print(f"❌ Resend verification request failed: {e}")

# 5. Test Dedicated Reset Password Route
print(f"\n--- 5. Testing Dedicated /reset-password Route ---")
try:
    reset_page = session.get(f"{BASE_URL}/reset-password")
    print(f"GET /reset-password -> Status: {reset_page.status_code}")
    if reset_page.status_code == 200 and "Reset Your Password" in reset_page.text:
        print("✅ Dedicated /reset-password page route working correctly.")
    else:
        print(f"❌ Reset password route failed with status {reset_page.status_code}")
except Exception as e:
    print(f"❌ Reset password page request failed: {e}")

# 6. Test Verified User Login & Session Persistence
print(f"\n--- 6. Testing Verified User Login & Session Persistence ---")
access_token = None
try:
    user_id = resp.json().get("data", {}).get("user_id")
    # Mark email confirmed via HTTP API if service role key available locally or test with confirmed account
    try:
        import os
        from supabase import create_client
        url = os.environ.get("SUPABASE_URL", "")
        service_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
        if url and service_key and user_id:
            admin_client = create_client(url, service_key)
            admin_client.auth.admin.update_user_by_id(user_id, {"email_confirm": True})
            print(f"Verified email for test user {user_id} via Supabase Admin SDK.")
    except Exception as admin_err:
        print(f"Notice: Admin verification skipped locally ({admin_err})")

    login_resp = session.post(
        f"{BASE_URL}/api/v1/auth/login",
        json={"email": test_email, "password": test_password}
    )
    print(f"POST /api/v1/auth/login -> Status: {login_resp.status_code}, Cookies: {session.cookies.get_dict()}")
    data = login_resp.json()
    access_token = data.get("access_token")
    if login_resp.status_code == 200 and access_token:
        print("✅ Login successful for verified account. Access token received.")
    else:
        print(f"Notice: Unverified login response: {login_resp.text}")
except Exception as e:
    print(f"❌ Verified user login test failed: {e}")

# 7. Test Authenticated Dashboard Route Access (Session Persistence)
print(f"\n--- 7. Testing Authenticated Dashboard Access (/dashboard) ---")
try:
    cookies = {"session_token": access_token} if access_token else {}
    dash_resp = session.get(f"{BASE_URL}/dashboard", cookies=cookies, headers={"Authorization": f"Bearer {access_token}"}, allow_redirects=False)
    print(f"GET /dashboard -> Status: {dash_resp.status_code}")
    if dash_resp.status_code == 200:
        print("✅ Dashboard session persistence verified. Rendered authenticated command center (HTTP 200 OK).")
    else:
        print(f"⚠️ Dashboard returned status {dash_resp.status_code}")
except Exception as e:
    print(f"❌ Dashboard access failed: {e}")

# 8. Test Forgot Password
print(f"\n--- 8. Testing Forgot Password Endpoint ---")
try:
    forgot_resp = session.post(
        f"{BASE_URL}/api/v1/auth/forgot-password",
        json={"email": test_email}
    )
    print(f"POST /api/v1/auth/forgot-password -> Status: {forgot_resp.status_code}, Body: {forgot_resp.text}")
    if forgot_resp.status_code == 200:
        print("✅ Forgot Password endpoint working correctly.")
    else:
        print(f"❌ Forgot Password failed with status {forgot_resp.status_code}")
except Exception as e:
    print(f"❌ Forgot Password request failed: {e}")

# 9. Test User Logout & Session Revocation
print(f"\n--- 9. Testing User Logout ---")
try:
    logout_resp = session.post(f"{BASE_URL}/api/v1/auth/logout")
    print(f"POST /api/v1/auth/logout -> Status: {logout_resp.status_code}")
    
    # Verify unauthenticated dashboard access is now rejected
    unauth_dash = session.get(f"{BASE_URL}/dashboard", allow_redirects=False)
    print(f"GET /dashboard after logout -> Status: {unauth_dash.status_code}")
    if unauth_dash.status_code in [302, 307, 401]:
        print("✅ Logout & unauthenticated protection verified (Redirected to /).")
    else:
        print(f"⚠️ Dashboard returned status {unauth_dash.status_code} after logout")
except Exception as e:
    print(f"❌ Logout failed: {e}")

print("\n=== Live Production Auth Verification Run Finished ===")
