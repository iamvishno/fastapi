from jose import JWTError, jwt
from datetime import datetime, timedelta
from . import schemas
from fastapi import status, HTTPException,Depends

from fastapi.security import OAuth2PasswordBearer


oauth2_schema = OAuth2PasswordBearer(tokenUrl='login')



#SECRET_KEY 
#ALGORITHM
#EXPRIRATON TIME

SECRET_KEY = "9f7d3b8c2e4a6f1d0a5c9b7e3f2d8c6a4b1e7f9d3c6a8b2e1f4d7c9a6b3e5f1"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp':expire})

    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return encoded_jwt


def verify_access_token(token:str, credentials_exception):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
        id:str = payload.get('user_id')

        if id is None:
            raise credentials_exception
        token_data = schemas.TokenData(id=id)
    except JWTError:
        raise credentials_exception
    
    return token_data
    


def get_current_user(token:str=Depends(oauth2_schema)):
    credentials_exception =HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Could not valid credentials",headers={"WWW-Authenticate": "Bearer"})

    return verify_access_token(token,credentials_exception)  
