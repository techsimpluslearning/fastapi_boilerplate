from fastapi import Header, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from db.db import get_db
from auth.user import decode_token
from services.user import get_user_by_id
from models.user import UserDB


async def get_current_user(token: str = Header(), db:AsyncSession = Depends(get_db)):
    payload = decode_token(token)
    user:UserDB | None  = await get_user_by_id(db, payload.get("user_id", 0))
    if not user:
        raise HTTPException(status_code=401, detail={"error":"You are unauthorized"})

    return user


async def is_admin(user: UserDB = Depends(get_current_user)):
    if user.role == "admin":
        return user

    raise HTTPException(status_code=401, detail={"error":"You are unauthorized"})

    

