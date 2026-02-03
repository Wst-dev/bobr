from db.actions.base import Actions
from uuid import UUID
from db.models import Task, StatusEnum
from sqlalchemy import select


class TaskActions(Actions):
    async def create_task(self, payload: str) -> UUID:
        new_task = Task(payload=payload)
        await self.add(new_task)
        await self.commit()
        new_task = await self.refresh(new_task)
        return new_task.id

    async def update_task_status(
        self, id: UUID, status: StatusEnum, result: str | None = None
    ) -> Task | None:
        task = await self.get_model(select(Task).where(Task.id == id))
        if task:
            task.status = status
            task.result = result
            await self.commit()
        return task

    async def get_task_by_id(self, id: UUID) -> Task | None:
        task = await self.get_model(select(Task).where(Task.id == id))
        return task
