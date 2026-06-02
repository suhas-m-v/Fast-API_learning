from fastapi import APIRouter,Depends,status
from src.Tasks import controller
from src.Utils.db import get_db
from src.Tasks.dtos import Tasks,UpdatedTasks,ResponseTasks
from sqlalchemy.orm import Session
from src.Users.models import UserTabb
from src.Utils.helpers import is_auth
from typing import List

task_route=APIRouter(prefix="/tasks")


@task_route.post("/add",response_model=ResponseTasks,status_code=status.HTTP_201_CREATED)
def create_tasks(ts:Tasks,db:Session=Depends(get_db),user:UserTabb=Depends(is_auth)):
    return controller.create_tasks(ts,db,user)

@task_route.get("/all_tasks",response_model=List[ResponseTasks],status_code=status.HTTP_201_CREATED)
def ger_all_tasks(db:Session=Depends(get_db),user:UserTabb=Depends(is_auth)):
    return controller.get_all_tasks(db,user)

@task_route.get("/all_tasks/{taskid}",response_model=UpdatedTasks,status_code=status.HTTP_200_OK)
def get_one_task(taskid:int,db:Session=Depends(get_db),user:UserTabb=Depends(is_auth)):
    return controller.get_one_task(taskid,db,user)

@task_route.put("/up_task/{taskid}",response_model=ResponseTasks,status_code=status.HTTP_201_CREATED)
def update_task(taskid:int,up_tsk:UpdatedTasks,db:Session=Depends(get_db),user:UserTabb=Depends(is_auth)):
    return controller.update_task(taskid,up_tsk,db,user)

@task_route.delete("/del_tasks/{taskid}",response_model=None,status_code=status.HTTP_204_NO_CONTENT)
def delete_task(taskid:int,db:Session=Depends(get_db),user:UserTabb=Depends(is_auth)):
    return controller.delete_task(taskid,db,user)

@task_route.delete("/del_all_tasks",response_model=None,status_code=status.HTTP_204_NO_CONTENT)
def delete_all(db:Session=Depends(get_db),user:UserTabb=Depends(is_auth)):
    return controller.delete_all(db,user)