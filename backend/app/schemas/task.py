from pydantic import BaseModel


class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None = None
    is_optional: bool

    class Config:
        from_attributes = True
