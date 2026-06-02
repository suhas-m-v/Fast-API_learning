from src.Utils.db import Base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey 

class Tasks(Base):
    __tablename__="tasks"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    description=Column(String)
    is_completed=Column(Boolean,default="False")
    
    user_id=Column(Integer,ForeignKey("UserTable.id", ondelete="CASCADE"))
    