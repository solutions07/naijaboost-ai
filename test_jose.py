import os
from jose import jwt

token = jwt.encode({"sub": "123", "email": "test@test.com"}, "secret", algorithm="HS256")
try:
    decoded = jwt.decode(token, "wrong_secret", algorithms=["HS256"], options={"verify_signature": False})
    print("Decoded:", decoded)
except Exception as e:
    print("Error:", e)
