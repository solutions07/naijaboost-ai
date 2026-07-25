import os
import hmac
import hashlib
import json
import requests
import uuid

secret_key = os.environ.get("PAYSTACK_SECRET_KEY", "sk_live_PLACEHOLDER")
url = "https://naijaboost-ai-955126834900.europe-west1.run.app/api/v1/payment/webhook/paystack"

payload = {
    "event": "charge.success",
    "data": {
        "reference": f"PYS_LIVE_TEST_{uuid.uuid4().hex[:8].upper()}",
        "amount": 300000,
        "customer": {
            "email": "test@example.com"
        },
        "metadata": {
            "user_id": "ceo_solutions007"
        }
    }
}

payload_bytes = json.dumps(payload, separators=(',', ':')).encode('utf-8')
signature = hmac.new(secret_key.encode('utf-8'), payload_bytes, hashlib.sha512).hexdigest()

headers = {
    "Content-Type": "application/json",
    "x-paystack-signature": signature
}

print("Executing webhook simulation against LIVE PRODUCTION...")
print(f"URL: {url}")
res = requests.post(url, data=payload_bytes, headers=headers)
print(f"Status Code: {res.status_code}")
print(f"Response: {res.text}")
