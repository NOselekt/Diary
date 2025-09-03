from pydantic import BaseModel


class UpdateTask(BaseModel):
    '''
    Model for updating a task.
    '''
    id: int
    content: str = None