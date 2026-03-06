from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, EmailStr


class StudentBase(BaseModel):
    name: str
    email: EmailStr


class StudentCreate(StudentBase):
    password: str


class StudentOut(StudentBase):
    id: int
    role: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    student_id: int


class TokenData(BaseModel):
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    student_id: Optional[int] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RoomBase(BaseModel):
    room_number: str
    capacity: int


class RoomCreate(RoomBase):
    pass


class RoomOut(RoomBase):
    id: int
    occupied: int

    class Config:
        from_attributes = True


class AllocationCreate(BaseModel):
    student_id: int
    room_id: int


class AllocationOut(BaseModel):
    id: int
    student_id: int
    room_id: int
    allocation_date: datetime

    class Config:
        from_attributes = True


class ComplaintBase(BaseModel):
    title: str
    description: str


ComplaintStatus = Literal["Open", "In Progress", "Closed"]


class ComplaintCreate(ComplaintBase):
    pass


class ComplaintOut(ComplaintBase):
    id: int
    student_id: int
    status: ComplaintStatus
    created_at: datetime

    class Config:
        from_attributes = True


class ComplaintUpdateStatus(BaseModel):
    status: ComplaintStatus

