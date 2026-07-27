from jose import jwt

token = jwt.encode({"sub": "123"}, "secret", algorithm="HS256")
claims = jwt.get_unverified_claims(token)
print("Claims:", claims)
