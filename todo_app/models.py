from pydantic import BaseModel

class ToDo(BaseModel):
    id:int
    task: str
    is_done: bool =False




