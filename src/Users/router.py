from fastapi import APIRouter,Depends,status,Request
from src.Users import controller
from src.Users.dtos import UserSchema,UserResponseSchema,UserLoginSchema
from src.Utils.db import get_db
from sqlalchemy.orm import Session
from fastapi.security import HTTPBearer

user_routes=APIRouter(prefix="/users")


@user_routes.post("/register",response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register_user(body:UserSchema,db:Session=Depends(get_db)):
    return controller.register_user(body,db)

@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login_user(body:UserLoginSchema,db : Session=Depends(get_db)):
    return controller.login_user(body,db)

@user_routes.get("/auth",status_code=status.HTTP_200_OK,response_model=UserResponseSchema)
def is_auth(request:Request,db:Session=Depends(get_db)):
    return controller.is_auth(request,db)