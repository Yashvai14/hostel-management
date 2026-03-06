## Hostel Room Allocation & Complaint Management System

### Folder structure

- `backend/` FastAPI application, database models, and REST API.
- `backend/migrations/` SQL schema for PostgreSQL.
- `frontend/` Next.js App Router frontend with TypeScript and Tailwind CSS.

### Backend setup (FastAPI + PostgreSQL)

1. Create and start PostgreSQL (example using default local instance):

```bash
createdb hostel_db
```

Or in `psql`:

```sql
CREATE DATABASE hostel_db;
```

2. Apply schema (optional, FastAPI will also create tables via SQLAlchemy):

```bash
psql -d hostel_db -f backend/migrations/001_init.sql
```

3. Configure environment variable (PowerShell example):

```powershell
$env:DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/hostel_db"
```

4. Install backend dependencies and run API:

```bash
cd backend
python -m venv venv


```

Backend will be available at `http://localhost:8000`.

### Frontend setup (Next.js + Tailwind + TS)

1. Install Node dependencies:

```bash
cd frontend
npm install
```

2. Run development server:

```bash
npm run dev
```

Frontend will be available at `http://localhost:3000`.

### Environment variable for frontend

Frontend expects the backend at `http://localhost:8000` by default. To override:

```bash
cd frontend
$env:NEXT_PUBLIC_API_BASE_URL = "http://localhost:8000"
npm run dev
```

### Authentication and roles

- Register students via `POST /auth/register` (use tools like curl or Postman).
- Login via the UI at `http://localhost:3000/` which calls `POST /auth/login`.
- Students have role `student` by default.
- To create an admin/warden, update the `role` column of a student row to `admin` in the `students` table.

### Key API endpoints

- `POST /auth/register` student registration.
- `POST /auth/login` login, returns JWT, role, and student id.
- `GET /rooms/available` list only rooms with remaining capacity (student).
- `GET /rooms` list all rooms (admin).
- `POST /rooms` create room (admin).
- `POST /allocations` allocate room to a student (admin).
- `GET /allocations/me` current student allocations.
- `GET /allocations` all allocations (admin).
- `POST /complaints` create complaint (student).
- `GET /complaints/me` complaints for current student.
- `GET /complaints` all complaints (admin).
- `PATCH /complaints/{id}/status` update complaint status (`Open`, `In Progress`, `Closed`) (admin).

