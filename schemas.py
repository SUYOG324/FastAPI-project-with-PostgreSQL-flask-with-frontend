# backend/schemas.py
from pydantic import BaseModel, EmailStr

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    course: str

class StudentResponse(StudentCreate):
    id: int
    class Config:
        from_attributes = True