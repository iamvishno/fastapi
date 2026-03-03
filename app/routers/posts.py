from fastapi import FastAPI, Response, status, HTTPException, Depends,APIRouter
from ..database import engine,get_db
from .. import schemas, models
from sqlalchemy.orm import Session
from typing import List
from .. import utils,oauth2
router = APIRouter(prefix='/ourposts',tags=['Posts'])



## Creating the post in the database
@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)): #,get_current_user: int=Depends(oauth2.get_current_user)
    print(current_user.id)
    new_posts = models.Post(owner_id = current_user.id,**post.dict())
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    return new_posts #{'OurPost':new_posts}

## Getting the posts from the our database
@router.get('/',status_code=status.HTTP_200_OK,response_model=List[schemas.Post])
def get_posts(db:Session = Depends(get_db)):
    db_posts = db.query(models.Post).all()
    return db_posts

## Retriving the specific post from the database
@router.get('/{id}')
def get_post(id:int,db:Session=Depends(get_db)):

    post = db.query(models.Post).filter(models.Post.id==id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    return post

## Deleting the post from the database
@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session=Depends(get_db),user_id: int = Depends(oauth2.get_current_user)
): #,user_id: int = Depends(oauth2.get_current_user)

    post = db.query(models.Post).filter(models.Post.id ==id)

    if not post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    
    post.delete(synchronize_session=False)
    db.commit()
    #db.refresh()
    return Response(status_code=status.HTTP_204_NO_CONTENT) #return {"message": "post is deleted"}


## Updating the Specific Post present in the database
@router.put('/{id}',status_code=status.HTTP_200_OK)
def update_post(id:int, post:schemas.PostCreate,db:Session=Depends(get_db),user_id: int = Depends(oauth2.get_current_user)):

    post_query = db.query(models.Post).filter(models.Post.id==id)
    updated_post = post_query.first()
    if not updated_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()
    return post_query.first() # {'Ourupdatedpost is : ': post_query.first()}
