# SkillForge

SkillForge is a production-minded learning platform that helps users define long-term goals, generate roadmaps, track daily progress, build projects, and analyze performance.

## System Design Overview

### Architecture
- **Backend (FastAPI + Clean Architecture)**
  - **Routers (API layer):** Request/response orchestration and HTTP concerns.
  - **Services (business logic):** Goal planning, progress tracking, analytics calculations.
  - **Repositories (data access):** SQLAlchemy queries and persistence.
  - **Models (SQLAlchemy):** Database schema and relationships.
  - **Schemas (Pydantic):** Validation, serialization, and API contracts.
  - **Dependency Injection:** `get_db` and `get_current_user` dependencies wired into routers.
- **Frontend (React + Tailwind)**
  - **Feature-first structure:** Each feature owns its UI and state.
  - **Reusable components:** Shared cards, navigation, layouts.
  - **API service layer:** Centralized Axios client and token handling.
  - **Context-based auth state:** Keeps JWT state synchronized.

### Folder Structure
```
backend/
  app/
    api/routers/        # FastAPI routers (auth, goals, progress, projects, analytics)
    core/               # Config, security, dependencies
    db/                 # Session and model metadata
    models/             # SQLAlchemy models
    repositories/       # Data access layer
    schemas/            # Pydantic schemas
    services/           # Business logic
    main.py             # FastAPI app entrypoint
  alembic/              # Migration scripts
  alembic.ini           # Alembic configuration
  requirements.txt      # Backend dependencies
frontend/
  src/
    api/                # Axios client and API helpers
    components/         # Shared UI components
    context/            # Auth context
    features/           # Feature-based pages (dashboard, goals, progress, projects, analytics)
    hooks/              # Custom hooks
    layouts/            # Layout wrappers
    routes/             # Protected routing
    styles/             # Tailwind styles
  index.html
  tailwind.config.js
  vite.config.ts
```

## Database Schema

### Users
- `id` (PK)
- `email` (unique)
- `full_name`
- `hashed_password`

### Goals
- `id` (PK)
- `user_id` (FK -> users)
- `title`, `description`, `target_date`, `status`

### Milestones
- `id` (PK)
- `goal_id` (FK -> goals)
- `title`, `description`, `order`

### Tasks
- `id` (PK)
- `milestone_id` (FK -> milestones)
- `title`, `description`, `is_optional`

### Projects
- `id` (PK)
- `user_id` (FK -> users)
- `milestone_id` (FK -> milestones, unique)
- `title`, `status`, `notes`

### Task Completions
- `id` (PK)
- `user_id` (FK -> users)
- `task_id` (FK -> tasks)
- `completed_on`

## Backend: Example API Requests & Responses

### Register
```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "dev@skillforge.io",
  "full_name": "Dev Learner",
  "password": "strongpassword"
}
```

```json
{
  "id": 1,
  "email": "dev@skillforge.io",
  "full_name": "Dev Learner"
}
```

### Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "dev@skillforge.io",
  "password": "strongpassword"
}
```

```json
{
  "access_token": "<jwt>",
  "token_type": "bearer"
}
```

### Create Goal
```http
POST /api/v1/goals
Authorization: Bearer <jwt>
Content-Type: application/json

{
  "title": "Become a Staff Engineer",
  "description": "Master architecture, leadership, and system design.",
  "target_date": "2026-03-01",
  "status": "active",
  "milestones": [
    {
      "title": "System Design Foundation",
      "description": "Distributed systems & scalability",
      "order": 1,
      "tasks": [
        {"title": "Read DDIA", "description": "Chapters 1-4", "is_optional": false},
        {"title": "Sketch service diagrams", "description": "Weekly", "is_optional": false}
      ]
    }
  ]
}
```

```json
{
  "id": 1,
  "title": "Become a Staff Engineer",
  "description": "Master architecture, leadership, and system design.",
  "target_date": "2026-03-01",
  "status": "active",
  "milestones": [
    {
      "id": 1,
      "title": "System Design Foundation",
      "description": "Distributed systems & scalability",
      "order": 1,
      "tasks": [
        {"id": 1, "title": "Read DDIA", "description": "Chapters 1-4", "is_optional": false},
        {"id": 2, "title": "Sketch service diagrams", "description": "Weekly", "is_optional": false}
      ]
    }
  ]
}
```

### Add Progress
```http
POST /api/v1/progress
Authorization: Bearer <jwt>
Content-Type: application/json

{
  "task_id": 1,
  "completed_on": "2024-10-01"
}
```

```json
{
  "id": 1,
  "task_id": 1,
  "completed_on": "2024-10-01"
}
```

## Running the Project Locally

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` for the UI and `http://localhost:8000/docs` for API docs.
