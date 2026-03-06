from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List


rooms: List[Dict[str, Any]] = [
    {"id": 1, "room_number": "A101", "capacity": 2, "occupied": 0},
    {"id": 2, "room_number": "A102", "capacity": 2, "occupied": 1},
    {"id": 3, "room_number": "B201", "capacity": 3, "occupied": 0},
]

allocations: List[Dict[str, Any]] = []
complaints: List[Dict[str, Any]] = []

_next_room_id = len(rooms) + 1
_next_allocation_id = 1
_next_complaint_id = 1


def get_rooms() -> List[Dict[str, Any]]:
    return list(rooms)


def add_room(room_number: str, capacity: int) -> Dict[str, Any]:
    global _next_room_id
    room = {
        "id": _next_room_id,
        "room_number": room_number,
        "capacity": capacity,
        "occupied": 0,
    }
    rooms.append(room)
    _next_room_id += 1
    return room


def find_room(room_id: int) -> Dict[str, Any] | None:
    return next((r for r in rooms if r["id"] == room_id), None)


def list_available_rooms() -> List[Dict[str, Any]]:
    return [r for r in rooms if r["occupied"] < r["capacity"]]


def add_allocation(student_id: int, room_id: int) -> Dict[str, Any]:
    global _next_allocation_id
    allocation = {
        "id": _next_allocation_id,
        "student_id": student_id,
        "room_id": room_id,
        "allocation_date": datetime.utcnow(),
    }
    allocations.append(allocation)
    _next_allocation_id += 1
    return allocation


def list_allocations() -> List[Dict[str, Any]]:
    return list(allocations)


def list_allocations_for_student(student_id: int) -> List[Dict[str, Any]]:
    return [a for a in allocations if a["student_id"] == student_id]


def add_complaint(student_id: int, title: str, description: str) -> Dict[str, Any]:
    global _next_complaint_id
    complaint = {
        "id": _next_complaint_id,
        "student_id": student_id,
        "title": title,
        "description": description,
        "status": "Open",
        "created_at": datetime.utcnow(),
    }
    complaints.append(complaint)
    _next_complaint_id += 1
    return complaint


def list_complaints() -> List[Dict[str, Any]]:
    return sorted(
        complaints,
        key=lambda c: (c["status"], -c["created_at"].timestamp()),
    )


def list_complaints_for_student(student_id: int) -> List[Dict[str, Any]]:
    return sorted(
        [c for c in complaints if c["student_id"] == student_id],
        key=lambda c: -c["created_at"].timestamp(),
    )


def update_complaint_status(complaint_id: int, status: str) -> Dict[str, Any] | None:
    complaint = next((c for c in complaints if c["id"] == complaint_id), None)
    if not complaint:
        return None
    complaint["status"] = status
    return complaint

