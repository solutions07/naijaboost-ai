import hmac
import hashlib
import json
import requests
import uuid

secret_key = "sk_live_YOUR_SECRET_KEY_HERE"
url = "http://127.0.0.1:8080/api/v1/payment/webhook/paystack"

payload = {
    "event": "charge.success",
    "data": {
        "reference": f"PYS_LIVE_{uuid.uuid4().hex[:12].upper()}",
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

print("Executing webhook simulation...")
print(f"Payload: {payload_bytes}")
print(f"Signature: {signature}")

res = requests.post(url, data=payload_bytes, headers=headers)
print(f"Status Code: {res.status_code}")
print(f"Response: {res.text}")
