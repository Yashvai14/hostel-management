from fastapi import APIRouter, HTTPException, status

import schemas
import demo_store

router = APIRouter(prefix="/rooms", tags=["rooms"])


@router.get("/available", response_model=list[schemas.RoomOut])
def list_available_rooms():
    return demo_store.list_available_rooms()


@router.post("/", response_model=schemas.RoomOut)
def create_room(room_in: schemas.RoomCreate):
    existing = next(
        (r for r in demo_store.get_rooms() if r["room_number"] == room_in.room_number),
        None,
    )

    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Room number already exists",
        )

    return demo_store.add_room(room_in.room_number, room_in.capacity)


@router.get("/", response_model=list[schemas.RoomOut])
def list_all_rooms():
    return sorted(demo_store.get_rooms(), key=lambda r: r["room_number"])