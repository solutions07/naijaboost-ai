from jose import jwt
import json

# create a dummy token with RS256
token = jwt.encode({"sub": "123"}, "secret", algorithm="HS256")
try:
    payload = jwt.decode(
        token,
        "wrong_secret",
        algorithms=["HS256", "ES256", "RS256"],
        options={"verify_signature": False, "verify_aud": False}
    )
    print("Success:", payload)
except Exception as e:
    print("Error:", e)
