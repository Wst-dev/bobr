from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.actions import TaskActions
from db import get_session
from models import TaskCreateRequest

router = APIRouter()


@router.post("/tasks")
async def create_tasks(
    data: TaskCreateRequest, session: AsyncSession = Depends(get_session)
):
    task_actions = TaskActions(session)
    task_id = await task_actions.create_task(data.payload)
    return {"task_id": task_id}
