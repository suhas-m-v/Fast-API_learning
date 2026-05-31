from fastapi import FastAPI
from src.Utils.db import engine,Base
from src.Tasks.models import Tasks
from src.Users.models import UserTabb
from src.Tasks.router import task_route
from src.Users.router import user_routes

Base.metadata.create_all(bind=engine)
app=FastAPI(title="Task Management")
app.include_router(task_route)
app.include_router(user_routes)