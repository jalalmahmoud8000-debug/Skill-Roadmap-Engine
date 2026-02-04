from pydantic import BaseModel

from app.schemas.milestone import MilestoneRead


class GoalBase(BaseModel):
    title: str
    description: str | None = None
    target_date: str | None = None
    status: str = "active"


class GoalCreate(GoalBase):
    milestones: list["MilestoneCreate"] | None = None


class GoalUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    target_date: str | None = None
    status: str | None = None


class GoalRead(GoalBase):
    id: int
    milestones: list[MilestoneRead] = []

    class Config:
        from_attributes = True


class MilestoneCreate(BaseModel):
    title: str
    description: str | None = None
    order: int = 0
    tasks: list["TaskCreate"] | None = None


class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    is_optional: bool = False


GoalCreate.model_rebuild()
