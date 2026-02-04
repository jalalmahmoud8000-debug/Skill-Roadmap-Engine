from app.models.goal import Goal
from app.models.milestone import Milestone
from app.models.task import Task
from app.repositories.goal_repository import GoalRepository
from app.schemas.goal import GoalCreate, GoalUpdate


class GoalService:
    def __init__(self, repository: GoalRepository) -> None:
        self.repository = repository

    async def list_goals(self, user_id: int) -> list[Goal]:
        return await self.repository.list_by_user(user_id)

    async def get_goal(self, user_id: int, goal_id: int) -> Goal | None:
        return await self.repository.get(goal_id, user_id)

    async def create_goal(self, user_id: int, data: GoalCreate) -> Goal:
        goal = Goal(
            user_id=user_id,
            title=data.title,
            description=data.description,
            target_date=data.target_date,
            status=data.status,
        )
        milestones: list[tuple[Milestone, list[Task]]] = []
        for index, milestone_data in enumerate(data.milestones or []):
            milestone = Milestone(
                title=milestone_data.title,
                description=milestone_data.description,
                order=milestone_data.order or index,
            )
            tasks: list[Task] = []
            for task_data in milestone_data.tasks or []:
                tasks.append(
                    Task(
                        title=task_data.title,
                        description=task_data.description,
                        is_optional=task_data.is_optional,
                    )
                )
            milestones.append((milestone, tasks))
        return await self.repository.create(goal, milestones)

    async def update_goal(self, goal: Goal, data: GoalUpdate) -> Goal:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(goal, field, value)
        return await self.repository.update(goal)
