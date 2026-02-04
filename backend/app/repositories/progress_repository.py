from datetime import date

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.progress import TaskCompletion


class ProgressRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_completion(self, completion: TaskCompletion) -> TaskCompletion:
        self.session.add(completion)
        await self.session.commit()
        await self.session.refresh(completion)
        return completion

    async def list_by_user(self, user_id: int) -> list[TaskCompletion]:
        result = await self.session.execute(
            select(TaskCompletion).where(TaskCompletion.user_id == user_id)
        )
        return result.scalars().all()

    async def count_completed(self, user_id: int) -> int:
        result = await self.session.execute(
            select(func.count(TaskCompletion.id)).where(TaskCompletion.user_id == user_id)
        )
        return int(result.scalar_one())

    async def count_completed_in_range(self, user_id: int, start: date, end: date) -> int:
        result = await self.session.execute(
            select(func.count(TaskCompletion.id)).where(
                TaskCompletion.user_id == user_id,
                TaskCompletion.completed_on >= start,
                TaskCompletion.completed_on <= end,
            )
        )
        return int(result.scalar_one())

    async def list_completion_dates(self, user_id: int) -> list[date]:
        result = await self.session.execute(
            select(TaskCompletion.completed_on).where(TaskCompletion.user_id == user_id)
        )
        return list(result.scalars().all())
