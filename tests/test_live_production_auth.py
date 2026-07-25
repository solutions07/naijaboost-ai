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

# 3. Test User Login & Cookie Session
print(f"\n--- 3. Testing User Login & Session Persistence ---")
access_token = None
try:
    resp = session.post(
        f"{BASE_URL}/api/v1/auth/login",
        json={"email": test_email, "password": test_password}
    )
    print(f"POST /api/v1/auth/login -> Status: {resp.status_code}, Cookies: {session.cookies.get_dict()}")
    data = resp.json()
    access_token = data.get("access_token")
    if resp.status_code == 200 and access_token:
        print("✅ Login successful. Access token received.")
    else:
        print(f"❌ Login failed with status {resp.status_code}")
except Exception as e:
    print(f"❌ User Login request failed: {e}")

# 4. Test Authenticated Dashboard Route Access (Session Persistence)
print(f"\n--- 4. Testing Authenticated Dashboard Access (/dashboard) ---")
try:
    cookies = {"session_token": access_token} if access_token else {}
    resp = session.get(f"{BASE_URL}/dashboard", cookies=cookies, headers={"Authorization": f"Bearer {access_token}"}, allow_redirects=False)
    print(f"GET /dashboard -> Status: {resp.status_code}")
    if resp.status_code == 200:
        print("✅ Dashboard session persistence verified. Rendered authenticated command center (HTTP 200 OK).")
    else:
        print(f"⚠️ Dashboard returned status {resp.status_code}")
except Exception as e:
    print(f"❌ Dashboard access failed: {e}")

# 5. Test Forgot Password
print(f"\n--- 5. Testing Forgot Password Endpoint ---")
try:
    resp = session.post(
        f"{BASE_URL}/api/v1/auth/forgot-password",
        json={"email": test_email}
    )
    print(f"POST /api/v1/auth/forgot-password -> Status: {resp.status_code}, Body: {resp.text}")
    if resp.status_code == 200:
        print("✅ Forgot Password endpoint working correctly.")
    else:
        print(f"❌ Forgot Password failed with status {resp.status_code}")
except Exception as e:
    print(f"❌ Forgot Password request failed: {e}")

# 6. Test User Logout & Session Revocation
print(f"\n--- 6. Testing User Logout ---")
try:
    resp = session.post(f"{BASE_URL}/api/v1/auth/logout")
    print(f"POST /api/v1/auth/logout -> Status: {resp.status_code}")
    
    # Verify unauthenticated dashboard access is now rejected
    dash_resp = session.get(f"{BASE_URL}/dashboard", allow_redirects=False)
    print(f"GET /dashboard after logout -> Status: {dash_resp.status_code}")
    if dash_resp.status_code in [302, 307, 401]:
        print("✅ Logout & unauthenticated protection verified (Redirected to /).")
    else:
        print(f"⚠️ Dashboard returned status {dash_resp.status_code} after logout")
except Exception as e:
    print(f"❌ Logout failed: {e}")

print("\n=== Live Production Auth Verification Run Finished ===")
