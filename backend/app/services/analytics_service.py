from datetime import date, timedelta

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.goal import Goal
from app.models.milestone import Milestone
from app.models.progress import TaskCompletion
from app.models.task import Task


class AnalyticsService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def completion_rate(self, user_id: int) -> dict[str, float | int]:
        total_tasks_query = (
            select(func.count(Task.id))
            .join(Milestone, Task.milestone_id == Milestone.id)
            .join(Goal, Milestone.goal_id == Goal.id)
            .where(Goal.user_id == user_id)
        )
        completed_query = select(func.count(TaskCompletion.id)).where(TaskCompletion.user_id == user_id)
        total_tasks = int((await self.session.execute(total_tasks_query)).scalar_one())
        completed_tasks = int((await self.session.execute(completed_query)).scalar_one())
        completion_rate = (completed_tasks / total_tasks) * 100 if total_tasks else 0.0
        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "completion_rate": round(completion_rate, 2),
        }

    async def consistency_metrics(self, user_id: int) -> dict[str, float | int]:
        dates_query = select(TaskCompletion.completed_on).where(TaskCompletion.user_id == user_id)
        dates = list((await self.session.execute(dates_query)).scalars().all())
        if not dates:
            return {"active_days": 0, "total_days": 0, "consistency_rate": 0.0}
        min_day = min(dates)
        max_day = max(dates)
        total_days = (max_day - min_day).days + 1
        active_days = len(set(dates))
        consistency_rate = (active_days / total_days) * 100 if total_days else 0.0
        return {
            "active_days": active_days,
            "total_days": total_days,
            "consistency_rate": round(consistency_rate, 2),
        }

    async def time_insights(self, user_id: int) -> dict[str, float]:
        today = date.today()
        weekly_start = today - timedelta(days=7)
        monthly_start = today - timedelta(days=30)
        daily_query = select(func.count(TaskCompletion.id)).where(
            TaskCompletion.user_id == user_id, TaskCompletion.completed_on == today
        )
        weekly_query = select(func.count(TaskCompletion.id)).where(
            TaskCompletion.user_id == user_id,
            TaskCompletion.completed_on >= weekly_start,
            TaskCompletion.completed_on <= today,
        )
        monthly_query = select(func.count(TaskCompletion.id)).where(
            TaskCompletion.user_id == user_id,
            TaskCompletion.completed_on >= monthly_start,
            TaskCompletion.completed_on <= today,
        )
        daily = int((await self.session.execute(daily_query)).scalar_one())
        weekly = int((await self.session.execute(weekly_query)).scalar_one())
        monthly = int((await self.session.execute(monthly_query)).scalar_one())
        return {
            "daily_average": round(daily, 2),
            "weekly_average": round(weekly / 7, 2),
            "monthly_average": round(monthly / 30, 2),
        }
