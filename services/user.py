from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.user import UserDB
from dtos.user import UserCreateDTO, UserUpdateDTO, UserLoginDTO
from fastapi import HTTPException, Header
from auth.user import get_password_hash, verify_password, create_access_token, decode_token


# CREATE USER
async def create_user(
    db: AsyncSession,
    user: UserCreateDTO
):
    user = user.model_dump()
    user["hashed_password"] = get_password_hash(user["password"])

    ### delete the raw password
    user.pop("password")

    db_user = UserDB(**user)

    db.add(db_user)

    await db.commit()
    await db.refresh(db_user)

    return db_user



async def get_user_by_id(
    db: AsyncSession,
    user_id: int
):
    result = await db.get(UserDB, user_id)
    return result

async def get_user_by_email(
    db: AsyncSession,
    email: str
):
    result = await db.scalars(
        select(UserDB).where(UserDB.email == email)
    )

    return result.first()


# UPDATE USER
async def update_user(
    db: AsyncSession,
    user_id: int,
    user_data: UserUpdateDTO
):
    db_user = await get_user_by_id(db, user_id)

    if not db_user:
        raise HTTPException(
                        status_code=404,
                        detail="User not found"
                    )

    update_data = user_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_user, key, value)

    await db.commit()
    await db.refresh(db_user)

    return db_user


# DELETE USER
async def delete_user(
    db: AsyncSession,
    user_id: int
):
    db_user = await get_user_by_id(db, user_id)

    if not db_user:
        raise HTTPException(
                        status_code=404,
                        detail="User not found"
                    )

    await db.delete(db_user)
    await db.commit()

    return db_user



async def login(loginDetails:UserLoginDTO,  db: AsyncSession):
    user: UserDB | None = await get_user_by_email(db, loginDetails.email)
    if not user:
        raise HTTPException(
            status_code=401,
            detail={"error":"You entered wrong username"}
        )

    isPassword = verify_password(loginDetails.password, user.hashed_password)
    if not isPassword:
        raise HTTPException(
            status_code=401,
            detail={"error":"You entered wrong password"}
        )


    token = create_access_token(user)
    return {"message":"User LoggedIn Successfully", "token":token}
    


async def is_authenticated(token: str, db:AsyncSession):
    payload = decode_token(token)
    user:UserDB | None = await get_user_by_id(db, payload["user_id"])
    if not user:
        raise HTTPException(
                    status_code=401,
                    detail={"error":"You are unauthorized"}
                )
    return user





