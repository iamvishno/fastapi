from pydantic import BaseModel,EmailStr
from typing import Optional
from datetime import datetime

# class Post(BaseModel):
#     title: str
#     content:str
#     published : bool = True


# class CreatePost(BaseModel):
#     title: str
#     content:str
#     published : bool = True

# class UpdatePost(BaseModel):
#     title: str
#     content:str
#     published : bool

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
    

class PostCreate(PostBase):
    pass  



#response for the user data

class UserOut(BaseModel):
    email: EmailStr
    created_at: datetime

#schema for the user credentials
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# pydentic model for the response the data send back to the user
class Post(PostBase):  #instead of putting postbase class we can reduce the repeation and getting the values 
    """ HERER THE VALUES ARE INHERITING FROM THE PostBase"""
    id :int
    created_at: datetime   # we can include id and created if we want databack user or fronted 
    owner_id :int
    owner: UserOut 
 
    class Config:
       from_attributes = True
       #orm_mode = True   # in pydentivc v2 orm is changed into from_attribute so replace orm to from-attibute to avoid the errors.


class UserCreate(BaseModel):
    email: EmailStr
    password: str

# #response for the user data

# class UserOut(BaseModel):
#     email: EmailStr
#     created_at: datetime

# #schema for the user credentials
# class UserLogin(BaseModel):
#     email: EmailStr
#     password: str


class Token(BaseModel):
    access_token : str
    token_type:str

class TokenData(BaseModel):
    id : Optional[int] = None
    

