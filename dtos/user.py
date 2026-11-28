from datetime import datetime
from pydantic import BaseModel, EmailStr, field_validator
import re

class UserCreateDTO(BaseModel):
    name: str
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:

        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")

        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least one uppercase letter")

        if not re.search(r"[a-z]", value):
            raise ValueError("Password must contain at least one lowercase letter")

        if not re.search(r"\d", value):
            raise ValueError("Password must contain at least one digit")

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\]\\/~`;' ]", value):
            raise ValueError("Password must contain at least one special character")

        return value

class UserUpdateDTO(BaseModel):
    name: str | None = None
    email: EmailStr | None = None


class UserResponseDTO(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime
    role:str


class UserLoginDTO(BaseModel):
    email: EmailStr
    password: str

