from fastapi import APIRouter

router = APIRouter()


@router.post("/tasks")
async def create_tasks():
    return {"message": "Task created"}
