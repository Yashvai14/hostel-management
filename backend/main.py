from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import auth_routes, room_routes, allocation_routes, complaint_routes

app = FastAPI(title="Hostel Room Allocation & Complaint Management API")

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_routes.router)
app.include_router(room_routes.router)
app.include_router(allocation_routes.router)
app.include_router(complaint_routes.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}

