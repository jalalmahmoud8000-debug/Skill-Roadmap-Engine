from datetime import date, timedelta

from app.models.progress import TaskCompletion
from app.repositories.progress_repository import ProgressRepository
from app.schemas.progress import TaskCompletionCreate


class ProgressService:
    def __init__(self, repository: ProgressRepository) -> None:
        self.repository = repository

    async def add_completion(self, user_id: int, data: TaskCompletionCreate) -> TaskCompletion:
        completion = TaskCompletion(user_id=user_id, task_id=data.task_id, completed_on=data.completed_on)
        return await self.repository.create_completion(completion)

    async def get_stats(self, user_id: int) -> dict[str, int]:
        today = date.today()
        week_start = today - timedelta(days=7)
        month_start = today - timedelta(days=30)
        total = await self.repository.count_completed(user_id)
        weekly = await self.repository.count_completed_in_range(user_id, week_start, today)
        monthly = await self.repository.count_completed_in_range(user_id, month_start, today)
        return {
            "total_tasks_completed": total,
            "weekly_completed": weekly,
            "monthly_completed": monthly,
        }

    async def get_streaks(self, user_id: int) -> dict[str, int]:
        dates = sorted(set(await self.repository.list_completion_dates(user_id)))
        if not dates:
            return {"current_streak": 0, "longest_streak": 0}
        longest = 1
        current = 1
        temp = 1
        for idx in range(1, len(dates)):
            if dates[idx] == dates[idx - 1] + timedelta(days=1):
                temp += 1
            else:
                temp = 1
            longest = max(longest, temp)
        if dates[-1] == date.today():
            for idx in range(len(dates) - 1, 0, -1):
                if dates[idx] == dates[idx - 1] + timedelta(days=1):
                    current += 1
                else:
                    break
        else:
            current = 0
        return {"current_streak": current, "longest_streak": longest}
