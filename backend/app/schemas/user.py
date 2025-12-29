from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID

# 1. Shared properties (what every user has)
class UserBase(BaseModel):
    email: EmailStr
    is_active: bool = True

# 2. Properties to receive via API on creation (User signs up)
class UserCreate(UserBase):
    password: str
    role: str = "LEARNER"  # Default to Learner

# 3. Properties to return to the client (NEVER return the password)
class UserResponse(UserBase):
    id: UUID
    role: str
    is_verified: bool
    created_at: datetime

    class Config:
        from_attributes = True