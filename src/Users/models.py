from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from src.Utils.db import Base

class UserTabb(Base):
    __tablename__="UserTable"
    
    id = Column(Integer,primary_key=True)
    name=Column(String)
    username=Column(String, nullable=False)
    hashPassword=Column(String, nullable=False)
    email=Column(String)
    
    

    