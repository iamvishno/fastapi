from fastapi import FastAPI
from . import  models
from .database import engine
from .routers import posts,users,auth
from .config import settings
from fastapi.middleware.cors import CORSMiddleware
## creating the database tables
models.Base.metadata.create_all(bind=engine)


app = FastAPI()

# def get_db(): i am importing into database file to get more usable
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

origins = ['https://www.google.com']  #we need to use our fronted url to allow that requests

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
def home():
    return {'Message': 'Hello World'}



# I Separated the code with separate files
    # #Testing the database seesion
    # @app.get('/Testdb',status_code=status.HTTP_201_CREATED)
    # def test_db(db:Session=Depends(get_db)):
    #     return {'message': 'Testing is Successufl'}


    # ## Creating the post in the database
    # @app.post('/ourposts',status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
    # def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db)):
    #     new_posts = models.Post(**post.dict())
    #     db.add(new_posts)
    #     db.commit()
    #     db.refresh(new_posts)
    #     return new_posts #{'OurPost':new_posts}

    # ## Getting the posts from the our database
    # @app.get('/ourposts',status_code=status.HTTP_200_OK,response_model=List[schemas.Post])
    # def get_posts(db:Session = Depends(get_db)):
    #     db_posts = db.query(models.Post).all()
    #     return db_posts

    # ## Retriving the specific post from the database
    # @app.get('/ourposts/{id}')
    # def get_post(id:int,db:Session=Depends(get_db)):

    #     post = db.query(models.Post).filter(models.Post.id==id).first()
    #     if not post:
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    #     return post

    # ## Deleting the post from the database
    # @app.delete('/ourposts',status_code=status.HTTP_204_NO_CONTENT)
    # def delete_post(id:int,db:Session=Depends(get_db)):

    #     post = db.query(models.Post).filter(models.Post.id ==id)

    #     if not post.first():
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
        
    #     post.delete(synchronize_session=False)
    #     db.commit()
    #     db.refresh()
    #     return Response(status_code=status.HTTP_204_NO_CONTENT) #return {"message": "post is deleted"}


    # ## Updating the Specific Post present in the database
    # @app.put('/ourposts/{id}',status_code=status.HTTP_200_OK)
    # def update_post(id:int, post:schemas.PostCreate,db:Session=Depends(get_db)):

    #     post_query = db.query(models.Post).filter(models.Post.id==id)
    #     updated_post = post_query.first()
    #     if not updated_post:
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
        
    #     post_query.update(post.dict(),synchronize_session=False)
    #     db.commit()
    #     return post_query.first() # {'Ourupdatedpost is : ': post_query.first()}


    # @app.post('/users',status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
    # def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):
    #     hash_password  = utils.hash(user.password)
    #     user.password = hash_password
    #     new_user =  models.User(**user.dict())
    #     db.add(new_user)
    #     db.commit()
    #     db.refresh(new_user)
    #     return new_user


app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)