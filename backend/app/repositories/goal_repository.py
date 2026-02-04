from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.goal import Goal
from app.models.milestone import Milestone
from app.models.task import Task


class GoalRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_by_user(self, user_id: int) -> list[Goal]:
        result = await self.session.execute(select(Goal).where(Goal.user_id == user_id))
        return result.scalars().unique().all()

    async def get(self, goal_id: int, user_id: int) -> Goal | None:
        result = await self.session.execute(
            select(Goal).where(Goal.id == goal_id, Goal.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, goal: Goal, milestones: list[tuple[Milestone, list[Task]]]) -> Goal:
        self.session.add(goal)
        await self.session.flush()
        for milestone, tasks in milestones:
            milestone.goal_id = goal.id
            self.session.add(milestone)
            await self.session.flush()
            for task in tasks:
                task.milestone_id = milestone.id
                self.session.add(task)
        await self.session.commit()
        await self.session.refresh(goal)
        return goal

    async def update(self, goal: Goal) -> Goal:
        self.session.add(goal)
        await self.session.commit()
        await self.session.refresh(goal)
        return goal
