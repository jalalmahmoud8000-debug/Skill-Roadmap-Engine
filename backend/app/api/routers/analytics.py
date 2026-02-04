from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.analytics import CompletionRateRead, ConsistencyRead, TimeInsightRead
from app.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/completion", response_model=CompletionRateRead)
async def completion_rate(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> CompletionRateRead:
    service = AnalyticsService(session)
    data = await service.completion_rate(current_user.id)
    return CompletionRateRead(**data)


@router.get("/consistency", response_model=ConsistencyRead)
async def consistency(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> ConsistencyRead:
    service = AnalyticsService(session)
    data = await service.consistency_metrics(current_user.id)
    return ConsistencyRead(**data)


@router.get("/time-insights", response_model=TimeInsightRead)
async def time_insights(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db),
) -> TimeInsightRead:
    service = AnalyticsService(session)
    data = await service.time_insights(current_user.id)
    return TimeInsightRead(**data)
