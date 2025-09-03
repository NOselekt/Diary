from fastapi import HTTPException, Request, Form, APIRouter, Depends, status
from fastapi.responses import Response, JSONResponse
from typing import Annotated
from sqlalchemy import select, update, insert, delete

from models import Task
from backend.async_database import get_database, AsyncSession
from schemas import CreateTask, UpdateTask

router = APIRouter(prefix = '/tasks')

@router.put("/create")
async def create_task(request: Request,
                      database: Annotated[AsyncSession, Depends(get_database)],
                      create_task: Annotated[CreateTask.CreateTask, Form()])-> JSONResponse:
    '''
    Creates a new task with a form from the client
    :param request: request
    :param database: database to work with
    :param create_task: form from the client
    :return: message about success error
    '''
    try:
        await database.execute(insert(Task).values(**dict(create_task)))
        await database.commit()
    except Exception as e:
        return JSONResponse({'ERROR': str(e)}, status_code = status.HTTP_503_SERVICE_UNAVAILABLE)
    return JSONResponse(status_code = status.HTTP_201_CREATED)

@router.post("/get")
async def get_task(request: Request,
                   database: Annotated[AsyncSession, Depends(get_database)],
                   id: int) -> Response:
    '''
    Return a task by id
    :param request: request
    :param database: database to work with
    :param id: id of the task to return
    :return: task the client is looking for
    '''
    try:
        result = await database.scalar(select(Task).where(Task.id == id))
    except Exception as e:
        return JSONResponse({'ERROR': str(e)}, status_code = status.HTTP_503_SERVICE_UNAVAILABLE)

    return Response(content=result,
                    media_type='application/json')

@router.put("/update")
async def update_task(request: Request,
                      database: Annotated[AsyncSession, Depends(get_database)],
                      update_task: Annotated[UpdateTask.UpdateTask, Form()]) -> JSONResponse:
    '''
    Updates a task with a form from the client (rewrites the whole task's content)
    :param request: request
    :param database: database to work with
    :param update_task: form of updating the task from the client
    :return: message about success or error
    '''
    if update_task.content:
        try:
            await database.execute(update(Task).values(content=update_task.content).where(Task.id==update_task.id))
            await database.commit()
        except Exception as e:
            return JSONResponse({'ERROR': str(e)}, status_code = status.HTTP_503_SERVICE_UNAVAILABLE)

    return JSONResponse(status_code = status.HTTP_202_ACCEPTED)


@router.delete("/delete")
async def delete_task(request: Request,
                      database: Annotated[AsyncSession, Depends(get_database)],
                      id: int) -> JSONResponse:
    '''
    Deletes a task by id
    :param request: request
    :param database: database to work with
    :param id: id of the task to delete
    :return: message of success or error
    '''
    try:
        await database.execute(delete(Task).where(Task.id == id))
        await database.commit()
    except Exception as e:
        return JSONResponse({'ERROR': str(e)}, status_code = status.HTTP_503_SERVICE_UNAVAILABLE)

    return JSONResponse(status_code = status.HTTP_202_ACCEPTED)


@router.post("get_all")
async def get_all_tasks(request: Request,
                        database: Annotated[AsyncSession, Depends(get_database)]) -> Response:
    '''
    Returns list of all tasks
    :param request: request
    :param database: database to work with
    :return: all tasks from the database
    '''
    try:
        result = (await database.scalars(select(Task))).all()
    except Exception as e:
        return JSONResponse({'ERROR': str(e)}, status_code = status.HTTP_503_SERVICE_UNAVAILABLE)

    return Response(content=result,
                    media_type='application/json')

@router.put("mark")
async def mark_task(request: Request,
                    database: Annotated[AsyncSession, Depends(get_database)],
                    id: int) -> JSONResponse:
    '''
    Marks a task by id
    :param request: request
    :param database: database to work with
    :param id: id of the task to mark
    :return: message of success or error
    '''
    try:
        await database.execute(update(Task).values(is_marked=True).where(Task.id == id))
        await database.commit()
    except Exception as e:
        return JSONResponse({'ERROR': str(e)}, status_code = status.HTTP_503_SERVICE_UNAVAILABLE)

    return JSONResponse(status_code = status.HTTP_202_ACCEPTED)