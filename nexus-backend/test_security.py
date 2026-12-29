import uuid

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token
)


password = "Nexus@12345"
hashed = hash_password(password)

print("Password hash:", hashed)

print(
    "Correct password:",
    verify_password(password, hashed)
)

print(
    "Wrong password:",
    verify_password("wrongpassword", hashed)
)

user_id = str(uuid.uuid4())

access_token = create_access_token(user_id)
refresh_token = create_refresh_token(user_id)

print("Access payload:", decode_token(access_token))

print(
    "Refresh payload:",
    decode_token(refresh_token, "refresh")
)

print(
    "Wrong token type:",
    decode_token(refresh_token, "access")
)

print(
    "Invalid token:",
    decode_token("fake-token")
)