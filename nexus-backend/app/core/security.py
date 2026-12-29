from datetime import datetime, timedelta, timezone
from uuid import uuid4
import jwt
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash

from app.core.config import settings

password_hasher=PasswordHash.recommended()

def hash_password(password:str)->str:
    return password_hasher.hash(password)

def verify_password(normal_password:str,hash_password:str)->bool:
    return password_hasher.verify(normal_password,hash_password)

def create_access_token(user_id:str)->str:
    now=datetime.now(timezone.utc)
    payload={
        "sub":str(user_id),
        "iat":now,
        "exp":now+timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        "type":"access",
        "jti":str(uuid4())
    }
    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

def decode_token(token:str,expected_type:str="access")->dict | None:
    try:
        payload=jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
            options={
                "require":["sub", "iat", "exp", "type", "jti"]
            }
        )
        if payload.get("type") != expected_type:
            return None
        return payload
    except InvalidTokenError as e:
        print("JWT ERROR:", type(e).__name__, str(e))
        return None

def create_refresh_token(user_id: str) -> str:
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        ),
        "type": "refresh",
        "jti": str(uuid4())
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )