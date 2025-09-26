from pydantic import BaseModel, ConfigDict, Field
from pydantic.networks import EmailStr
from typing import Optional, List


# ----------------- USER SCHEMAS -----------------

class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# ----------------- BOOK SCHEMAS -----------------

class BookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    published_year: Optional[int] = None
    available: Optional[bool] = True


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookResponse(BookBase):
    id: int
    owner_id: Optional[int] = None   # Links book to user (can be null for books without owner)
    owner_username: Optional[str] = None  # Username of the book owner

    model_config = ConfigDict(from_attributes=True)


# ----------------- TOKEN SCHEMAS -----------------

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None
