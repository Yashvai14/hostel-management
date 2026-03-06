from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
import schemas

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.StudentOut)
def register_student(student_in: schemas.StudentCreate):
    return schemas.StudentOut(
        id=1,
        name=student_in.name,
        email=student_in.email,
        role="student"
    )


@router.post("/login", response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    username = form_data.username
    role = "admin" if "admin" in username.lower() else "student"
    student_id = 1

    return schemas.Token(
        access_token="demo-token",
        role=role,
        student_id=student_id
    )