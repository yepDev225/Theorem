from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
import uuid

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

class UserInDB(UserBase):
    id: uuid.UUID
    is_active: bool
    math_level: int
    total_xp: int
    wins: int
    losses: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserPublic(BaseModel):
    id: uuid.UUID
    username: str
    math_level: int
    total_xp: int
    wins: int
    losses: int