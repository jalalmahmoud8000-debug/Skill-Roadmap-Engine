from app.models.project import Project
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    def __init__(self, repository: ProjectRepository) -> None:
        self.repository = repository

    async def list_projects(self, user_id: int) -> list[Project]:
        return await self.repository.list_by_user(user_id)

    async def get_project(self, user_id: int, project_id: int) -> Project | None:
        return await self.repository.get(project_id, user_id)

    async def create_project(self, user_id: int, data: ProjectCreate) -> Project:
        project = Project(
            user_id=user_id,
            milestone_id=data.milestone_id,
            title=data.title,
            status=data.status,
            notes=data.notes,
        )
        return await self.repository.create(project)

    async def update_project(self, project: Project, data: ProjectUpdate) -> Project:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(project, field, value)
        return await self.repository.update(project)
