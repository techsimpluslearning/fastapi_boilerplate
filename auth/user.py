from pwdlib import PasswordHash
import jwt
from models.user import UserDB
from core.config import get_settings
from datetime import datetime, timedelta, UTC
from fastapi import HTTPException

settings = get_settings()

password_hash = PasswordHash.recommended()

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def get_password_hash(password):
    return password_hash.hash(password)


def create_access_token(userDetails:UserDB):
    now = datetime.now(UTC)
    payload = {
        "iat":now,
        "exp": now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        "user_id":userDetails.id,
        "username":userDetails.email,
        "role":userDetails.role
    }

    return jwt.encode(payload, key=settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_token(token:str):
    try:
        payload = jwt.decode(token, key=settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401, detail="Invalid Token"
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(
                    status_code=401, detail="Token Expired, Login Again"
                )
    


