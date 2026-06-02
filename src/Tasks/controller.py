from src.Users.models import UserTabb
from src.Tasks.dtos import Tasks
from src.Tasks import dtos
from src.Tasks import models
from sqlalchemy.orm import Session
from fastapi import HTTPException,status


def create_tasks(ts:Tasks,db:Session,user:UserTabb):
    new_tsk=models.Tasks(**ts.model_dump())
    new_tsk.user_id=user.id
    db.add(new_tsk)
    db.commit()
    db.refresh(new_tsk)
    return new_tsk

def get_all_tasks(db:Session,user:UserTabb):
    all_tasks=db.query(models.Tasks).filter(models.Tasks.user_id==user.id).all()
    # Change line 15 in src/Tasks/controller.py to:
    return all_tasks
    
def get_one_task(taskid:int,db:Session,user:UserTabb):
    onetsk=db.query(models.Tasks).filter(models.Tasks.user_id==user.id,models.Tasks.id == taskid).first()
    if not onetsk:
        raise HTTPException(404,"Task not found 🤬")
        
    return onetsk

def update_task(taskid:int,uptsk:dtos.UpdatedTasks,db:Session,user:UserTabb):
    tsk=db.query(models.Tasks).filter(models.Tasks.user_id==user.id,models.Tasks.id == taskid).first()
    if not tsk:
       raise HTTPException(404,"Task not found 🤬")
   
    if tsk.user_id!=user.id:
        raise HTTPException(404,"you are not authorised")
    
    up_tsk=uptsk.model_dump(exclude_unset=True)
    for key,value in up_tsk.items():
        setattr(tsk,key,value)
    db.commit()
    db.refresh(tsk)
    return tsk

def delete_task(taskid:int,db:Session,user:UserTabb):
    tsk=db.query(models.Tasks).filter(models.Tasks.user_id==user.id,models.Tasks.id == taskid).first()
    if not tsk:
        raise HTTPException(404,"Task not found 🤬")
    
    
    db.delete(tsk)
    db.commit()
    return None
    
def delete_all(db:Session,user:UserTabb):
    try:
        dell=db.query(models.Tasks).delete()
        
        db.commit()
        return None
    except Exception as e:
        # Rollback database changes if anything breaks
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while deleting data: {str(e)}"
        )

    
    