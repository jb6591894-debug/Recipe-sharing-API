from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True


class RecipeCreate(BaseModel):
    title: str
    description: Optional[str] = None
    ingredients: str
    instructions: str


class RecipeOut(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    ingredients: str
    instructions: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    owner_id: int

    class Config:
        orm_mode = True


class ReviewCreate(BaseModel):
    rating: int
    comment: Optional[str] = None
    user_id: int
    recipe_id: int


class ReviewOut(BaseModel):
    id: int
    rating: int
    comment: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    user_id: int
    recipe_id: int

    class Config:
        orm_mode = True