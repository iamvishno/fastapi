from fastapi import FastAPI, Response, status, HTTPException, Depends,APIRouter
from ..database import engine,get_db
from .. import schemas, models
from sqlalchemy.orm import Session
from typing import List
from .. import utils

router = APIRouter(prefix='/users',tags=['Users'])


@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):
    hash_password  = utils.hash(user.password)
    user.password = hash_password
    new_user =  models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user