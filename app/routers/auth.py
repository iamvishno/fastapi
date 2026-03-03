from fastapi import APIRouter,Depends, status, HTTPException,Response
from ..database import get_db
from sqlalchemy.orm import Session
from .. import schemas, models,utils
from .. import oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(tags=['Authentication'])

@router.post('/login')
def login(user_credentials:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)): #schemas.UserLogin
    
    # user_credential retun like that here
    # { username: '<>',password: '<>'   }
    
    
    user = db.query(models.User).filter(models.User.email==user_credentials.username).first() #credential.email # oatuth2 form is with username,password
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")
    if not utils.verify(user_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")
    
    # create a token
    access_token = oauth2.create_access_token(data = {'user_id':user.id})
    # return toke

    return {'access_token': access_token,"token_type":"bearer"}
    

    
