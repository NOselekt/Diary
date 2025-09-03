from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from routers import TasksRouter

app = FastAPI()

@app.get("/")
async def main() -> RedirectResponse:
    '''
        Responsible for the main page.
    '''
    return RedirectResponse("/docs")

app.include_router(TasksRouter.router)