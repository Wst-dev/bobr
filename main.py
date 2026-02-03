import asyncio
from fastapi import FastAPI
import uvicorn

from db import create_tables
from mq import Consumer
from routers import tasks_router
from services import settings


app = FastAPI()
app.include_router(tasks_router)


@app.on_event("startup")
async def startup_event():
    await create_tables()
    consumer = Consumer()
    asyncio.create_task(consumer.run())


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info",
        reload=True if settings.mode == "test" else False,
    )
