from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(..., max_length=2000)
    # max_length=2000 means Pydantic rejects anything longer
    # before it even reaches bcrypt

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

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
        from_attributes = True

class ReviewCreate(BaseModel):
    comment: str
    rating: float  # between 1.0 and 5.0

class ReviewOut(BaseModel):
    id: int
    comment: str
    rating: float
    recipe_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True