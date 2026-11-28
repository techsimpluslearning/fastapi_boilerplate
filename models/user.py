from datetime import datetime
from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import mapped_column, Mapped, relationship
from db.db import Base


class UserDB(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(250), unique=True)
    name : Mapped[str] = mapped_column(String(100))
    hashed_password: Mapped[str | None] = mapped_column(String(255), default="")
    role: Mapped[str | None] = mapped_column(String(100), default="user") ## user, admin
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    


