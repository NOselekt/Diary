from pydantic import BaseModel
from datetime import datetime


class CreateTask(BaseModel):
    '''
    Model for creating a task.
    '''
    name: str = None
    creation_date: datetime = datetime.now()
    content: str = None
    is_marked: bool = False