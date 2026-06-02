#token sending
from fastapi import Request,HTTPException,status,Depends
from src.Utils.settings import settings
from src.Utils.db import get_db
from src.Users.models import UserTabb
from sqlalchemy.orm import Session
from jwt.exceptions import InvalidTokenError
import jwt



def is_auth(request: Request, db : Session=Depends(get_db)):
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
