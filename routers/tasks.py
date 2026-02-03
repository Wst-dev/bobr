from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.actions import TaskActions
from db import get_session
from mq import send_message
from uuid import UUID
from models import TaskCreateRequest

router = APIRouter()


@router.post("/tasks")
async def create_tasks(
    data: TaskCreateRequest, session: AsyncSession = Depends(get_session)
):
    task_actions = TaskActions(session)
    task_id = await task_actions.create_task(data.payload)
    await send_message(str(task_id))
    return {"task_id": task_id}


@router.get("/tasks")
async def get_task(task_id: UUID, session: AsyncSession = Depends(get_session)):
    task_actions = TaskActions(session)
    task = await task_actions.get_task_by_id(task_id)
    if task:
        return {
            "id": task.id,
            "payload": task.payload,
            "status": task.status,
            "result": task.result,
        }
    return {"error": "Task not found"}
