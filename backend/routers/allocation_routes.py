from fastapi import APIRouter, HTTPException, status

import schemas
import demo_store

router = APIRouter(prefix="/allocations", tags=["allocations"])


@router.post("/", response_model=schemas.AllocationOut)
def allocate_room(allocation_in: schemas.AllocationCreate):
    room = demo_store.find_room(allocation_in.room_id)

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    existing_allocation = next(
        (a for a in demo_store.allocations if a["student_id"] == allocation_in.student_id),
        None,
    )

    if existing_allocation is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student already has a room allocated",
        )

    if room["occupied"] >= room["capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Room is full",
        )

    room["occupied"] += 1
    return demo_store.add_allocation(allocation_in.student_id, allocation_in.room_id)


@router.get("/me", response_model=list[schemas.AllocationOut])
def get_my_allocations(student_id: int):
    return demo_store.list_allocations_for_student(student_id)


@router.get("/", response_model=list[schemas.AllocationOut])
def list_allocations():
    return demo_store.list_allocations()