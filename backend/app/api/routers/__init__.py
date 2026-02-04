from app.api.routers.analytics import router as analytics
from app.api.routers.auth import router as auth
from app.api.routers.goals import router as goals
from app.api.routers.progress import router as progress
from app.api.routers.projects import router as projects

__all__ = ["auth", "goals", "progress", "projects", "analytics"]
