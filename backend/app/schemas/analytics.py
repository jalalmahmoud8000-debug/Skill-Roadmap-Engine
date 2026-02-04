from pydantic import BaseModel


class CompletionRateRead(BaseModel):
    total_tasks: int
    completed_tasks: int
    completion_rate: float


class ConsistencyRead(BaseModel):
    active_days: int
    total_days: int
    consistency_rate: float


class TimeInsightRead(BaseModel):
    daily_average: float
    weekly_average: float
    monthly_average: float
