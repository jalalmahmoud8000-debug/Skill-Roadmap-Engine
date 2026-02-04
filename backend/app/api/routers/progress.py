from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repositories.progress_repository import ProgressRepository
from app.schemas.progress import StatsRead, StreakRead, TaskCompletionCreate, TaskCompletionRead
from app.services.progress_service import ProgressService

router = APIRouter(prefix="/progress", tags=["progress"])


@router.post("/", response_model=TaskCompletionRead, status_code=status.HTTP_201_CREATED)
async def add_completion(
    payload: TaskCompletionCreate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> TaskCompletionRead:
    service = ProgressService(ProgressRepository(session))
    return await service.add_completion(current_user.id, payload)


@router.get("/stats", response_model=StatsRead)
async def get_stats(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> StatsRead:
    service = ProgressService(ProgressRepository(session))
    data = await service.get_stats(current_user.id)
    return StatsRead(**data)


@router.get("/streaks", response_model=StreakRead)
async def get_streaks(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> StreakRead:
    service = ProgressService(ProgressRepository(session))
    data = await service.get_streaks(current_user.id)
    return StreakRead(**data)
