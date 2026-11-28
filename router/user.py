from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from auth.dep import get_current_user, is_admin
from models.user import UserDB

from db.db import get_db

from dtos.user import (
    UserCreateDTO,
    UserUpdateDTO,
    UserResponseDTO,
    UserLoginDTO
)

from services import user as user_crud


router = APIRouter(
    prefix="/users"
)


# CREATE USER
@router.post(
    "/",
    response_model=UserResponseDTO,
    status_code=status.HTTP_201_CREATED
)
async def create_user(
    user: UserCreateDTO,
    db: AsyncSession = Depends(get_db)
):
    try:
        existing_user = await user_crud.get_user_by_email(
            db, user.email
        )

        if existing_user:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

        return await user_crud.create_user(db, user)

    except IntegrityError:
        await db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )


# UPDATE USER
@router.patch(
    "/",
    response_model=UserResponseDTO
)
async def update_user(
    user_data: UserUpdateDTO,
    db: AsyncSession = Depends(get_db),
    user:UserDB = Depends(get_current_user)
):
    try:
        user = await user_crud.update_user(
            db, user.id, user_data
        )
        return user

    except IntegrityError:
        await db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )



@router.post("/login")
async def login(loginDetails:UserLoginDTO,  db: AsyncSession = Depends(get_db)):
    return await user_crud.login(loginDetails, db)


@router.get("/auth/me", response_model=UserResponseDTO)
async def is_authenticated(token: str = Header(), db: AsyncSession = Depends(get_db)):
    return await user_crud.is_authenticated(token, db)
