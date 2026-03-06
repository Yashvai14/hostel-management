from fastapi import APIRouter, HTTPException, status

import schemas
import demo_store

router = APIRouter(prefix="/complaints", tags=["complaints"])


@router.post("/", response_model=schemas.ComplaintOut)
def create_complaint(complaint_in: schemas.ComplaintCreate):
    student_id = 1
    return demo_store.add_complaint(
        student_id,
        complaint_in.title,
        complaint_in.description
    )


@router.get("/me", response_model=list[schemas.ComplaintOut])
def list_my_complaints():
    student_id = 1
    return demo_store.list_complaints_for_student(student_id)


@router.get("/", response_model=list[schemas.ComplaintOut])
def list_all_complaints():
    return demo_store.list_complaints()


@router.patch("/{complaint_id}/status", response_model=schemas.ComplaintOut)
def update_complaint_status(complaint_id: int, status_in: schemas.ComplaintUpdateStatus):

    complaint = demo_store.update_complaint_status(
        complaint_id,
        status_in.status
    )

    if not complaint:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Complaint not found",
        )

    return complaint