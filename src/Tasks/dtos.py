from pydantic import BaseModel
from typing import Optional


class Tasks(BaseModel):
    
    name:str
    description:str
    is_completed:bool=False

class ResponseTasks(BaseModel):
    id:int
    name:str
    description:str
    is_completed:bool=False
    user_id:int
    
class UpdatedTasks(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None