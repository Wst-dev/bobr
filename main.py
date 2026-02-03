import asyncio
from fastapi import FastAPI
import uvicorn


from routers import tasks_router
from services import settings


app = FastAPI()
app.include_router(tasks_router)


async def run_api():
    cf = uvicorn.Config(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info",
        reload=True if settings.mode == "test" else False,
    )
    server = uvicorn.Server(cf)
    try:
        await server.serve()
    finally:
        await server.shutdown()


if __name__ == "__main__":
    asyncio.run(run_api())
