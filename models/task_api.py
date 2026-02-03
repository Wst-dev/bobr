from pydantic import BaseModel


class TaskCreateRequest(BaseModel):
    payload: str
