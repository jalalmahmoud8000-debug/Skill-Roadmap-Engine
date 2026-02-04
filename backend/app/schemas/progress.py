from datetime import date

from pydantic import BaseModel


class TaskCompletionCreate(BaseModel):
    task_id: int
    completed_on: date


class TaskCompletionRead(BaseModel):
    id: int
    task_id: int
    completed_on: date

    class Config:
        from_attributes = True


class StreakRead(BaseModel):
    current_streak: int
    longest_streak: int


class StatsRead(BaseModel):
    total_tasks_completed: int
    weekly_completed: int
    monthly_completed: int
