from pydantic import BaseModel


class ProjectBase(BaseModel):
    title: str
    status: str = "planned"
    notes: str | None = None


class ProjectCreate(ProjectBase):
    milestone_id: int


class ProjectUpdate(BaseModel):
    title: str | None = None
    status: str | None = None
    notes: str | None = None


class ProjectRead(ProjectBase):
    id: int
    milestone_id: int

    class Config:
        from_attributes = True
