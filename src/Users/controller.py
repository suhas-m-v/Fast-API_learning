from src.Users.dtos import UserSchema, UserLoginSchema
from sqlalchemy.orm import Session
from pwdlib import PasswordHash
from src.Users.models import UserTabb
from fastapi import HTTPException,status,Request
from src.Utils.settings import settings
from datetime import datetime,timedelta
import jwt
from jwt import InvalidTokenError


password_hash = PasswordHash.recommended()


#encrypt password
def get_password_hash(password):
    return password_hash.hash(password)

#decrypt password
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def register_user(body:UserSchema,db:Session):
    is_user=db.query(UserTabb).filter(body.username==UserTabb.username).first()
    if is_user:
        raise HTTPException(404,detail="Username already exists..")
    is_email=db.query(UserTabb).filter(body.email==UserTabb.email).first()
    if is_email:
        raise HTTPException(404,detail="Email aleady exists..")
    
    user_data=body.model_dump()
    plain_password=user_data.pop("password")
    user_data["hashPassword"]=get_password_hash(plain_password)
    new_user=UserTabb(**user_data)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(body : UserLoginSchema, db : Session):
    user=db.query(UserTabb).filter(body.username==UserTabb.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Wrong user name..")
    if not verify_password(body.password,user.hashPassword):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Wrong password..")
    
    exp_time= datetime.now() + timedelta(settings.EXPIRE_MINUTES)
    token=jwt.encode({"_user_id":user.id,"exp":exp_time.timestamp()},settings.SECRET_KEY,settings.ALGORITHM)
    
    return token

#token sending
def is_auth(request: Request, db : Session):
    try:
        token=request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="you are not authorised..")
        token=token.split(" ")[-1]
        data=jwt.decode(token,settings.SECRET_KEY,settings.ALGORITHM)
        user_id=data.get("_user_id")
        user=db.query(UserTabb).filter(UserTabb.id==user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="you are not authorised..")

        return user
    except InvalidTokenError:
        raise  HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="you are not authorised..")
