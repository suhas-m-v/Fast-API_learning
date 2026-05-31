
from src.Tasks.dtos import Tasks
from src.Tasks import dtos
from src.Tasks import models
from sqlalchemy.orm import Session
from fastapi import HTTPException


def create_tasks(ts:Tasks,db:Session):
    db.add(models.Tasks(**ts.model_dump()))
    db.commit()
    return ts

def get_all_tasks(db:Session):
    all_tasks=db.query(models.Tasks).all()
    # Change line 15 in src/Tasks/controller.py to:
    return all_tasks
    
def get_one_task(taskid:int,db:Session):
    onetsk=db.query(models.Tasks).get(taskid)
    if not onetsk:
        raise HTTPException(404,"Task not found 🤬")
        
    return onetsk

def update_task(taskid:int,uptsk:dtos.UpdatedTasks,db:Session):
    tsk=db.get(models.Tasks,taskid)
    if not tsk:
       raise HTTPException(404,"Task not found 🤬")
    
    up_tsk=uptsk.model_dump(exclude_unset=True)
    for key,value in up_tsk.items():
        setattr(tsk,key,value)
    db.commit()
    db.refresh(tsk)
    return tsk

def delete_task(taskid:int,db:Session):
    tsk=db.get(models.Tasks,taskid)
    if not tsk:
        raise HTTPException(404,"Task not found 🤬")
    
    
    db.delete(tsk)
    db.commit()
    return None
    
    
    