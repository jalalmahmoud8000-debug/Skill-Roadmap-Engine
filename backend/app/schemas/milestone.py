from pydantic import BaseModel

from app.schemas.task import TaskRead


class MilestoneBase(BaseModel):
    title: str
    description: str | None = None
    order: int = 0


class MilestoneRead(MilestoneBase):
    id: int
    tasks: list[TaskRead] = []

    class Config:
        from_attributes = True
