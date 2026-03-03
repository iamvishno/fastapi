from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
#from .models import Post # Post class or we can do like import schemas  and use schmas.Post

from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from . import models, schemas#import models
from .database import Base 
from .database import engine,SessionLocal
from sqlalchemy.orm import Session

Post = schemas.PostBase
models.Base.metadata.create_all(bind=engine)

app = FastAPI()
#app = FastAPI(docs_url="/docs",redoc_url="/redoc")

# - `pydantic` -> We use pydentic how the schema will look like how the data look like string or list like thatkind of t


# Dependency we can put this get_db function in our database.py so that all database related stuff present in the database.py
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()





@app.get('/')
def home():
    return "Hello World"

#Testing the sqlalchemy
@app.get("/sqlalchemy")
def test_posts(db: Session = Depends(get_db)): #`db: Session = Depends(get_db)` means FastAPI uses dependency injection to call `get_db()`, create a new database session (`SessionLocal()`), inject that session into the `db` variable for the current request, and automatically close it after the request is completed.
    posts = db .query(models.Post).all()
    return {'Status': posts}


# @app.post('/createposts')
# def create_post(payload:dict= Body(...)):
#     print('Printhing the payload',payload)
#     return {"New_Post": f"Title of the post {payload['Title']} content: {payload['Content']} "} 

## if when run the post request with the values are giving the in the body using postman we can try to in post we can post and get the values.
## /createpost -> it return the valus that are posted in body of postman of this post request


# the api will expect the data to create post like title:str, contenet:str , categroy , Bool, .. we don't need other data we expect the data from the user like this. we don't need other piece of the data.

# @app.post('/createposts')
# def create_post(post:Post): # how the data look like
#     print(post)  
#     print('Title',post.title)
#     print('published value', post.published)
#     print(post.rating)
#     print(post.dict()) ## printing the data into dictionary format # converting our pydentic model to the dictinonary here our pydantic model (CLASS POST CLASS INHERITANCE FROM THE BASE MODEL OF PYDENTIC)
#     #return {"New_Post": f"Title of the post {new_post.title} Content: {new_post.content} Published : {new_post.published} "} 
#     return post.dict() # sending the data back into dictionary format.


#Database Connection
while True:
    try:
        conn = psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='551255',cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print('Database Connection Was Succesfull')
        break
    except Exception as error:
        print('Connecting to database failed')
        print('Error :', error)
        time.sleep(2)



my_posts = [{'title':'title of the post1',"content":"content of the post","id":2},
            {'title':'DRINK',"content":"I LIKE TEA","id":3}]
# like here id mean unique kind of that because in the feature if we want to fetch or do some tasks then we can do with specific id or specific key of the post

# @app.get('/posts')
# def get_posts():
#     cursor.execute("""select * from posts""")
#     db_posts = cursor.fetchall()
#     #print(db_posts)
#     return { "data": db_posts}

@app.get('/posts') #using the sqlalchemy database session connecition
def get_posts(db: Session = Depends(get_db)):
    #cursor.execute("""select * from posts""")
    #db_posts = cursor.fetchall()
    #print(db_posts)
    db_posts = db.query(models.Post).all()
    return { "data": db_posts}

@app.post('/posts')
def create_posts(post:Post,db: Session = Depends(get_db)):
    # post_dict = post.dict()
    # post_dict['id'] = randrange(0,100000)
    # my_posts.append(post_dict)
    # print(post)
    # print('---------------')
    # print(my_posts)
    #cursor.execute("""insert into post (title,content,published) values(%s, %s, %s) returning * """,(post.title,post.content,post.published))
    # cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,(post.title,post.content,post.published))
    # new_post_db = cursor.fetchone()
    # conn.commit()
    
    #new_post_db = models.Post(title=post.title,content=post.content,published=post.published) # creating the new post with sql alchemy
    new_post_db = models.Post(**post.dict())
    db.add(new_post_db)
    db.commit()
    db.refresh(new_post_db)
    return {'data':new_post_db}


## Retriving the specific post -Learning
# @app.get('/posts/{id}')
# def specific_post(id:int):
#     for post in my_posts:
#         if post['id'] == id:
#             return {'Specific Post': post}
    
#     return {"message": "Post not found"}


def find_post(id):
    for post in my_posts:
        if post['id']==id:
            return post
    
def find_index_post(id):
    for i,post in enumerate(my_posts):
        if post['id']==id:
            return i


## Retriving the specific post
@app.get("/posts/{id}",status_code=status.HTTP_201_CREATED)
def get_post( id:int,db:Session=Depends(get_db)): # to manipulate the response
    # print(id)
    # #cursor.execute('''select * from posts where id = 1''')
    # cursor.execute( # This one is work with exact id i mean getting specif post from the database my id values from the path parameters
    # "SELECT * FROM posts WHERE id = %s",
    # (id,)   # tuple (very important comma)
    # )
    # test_post_db = cursor.fetchone()
    test_post_db = db.query(models.Post).filter(models.Post.id == id).first()
    print(test_post_db)
    #post = find_post(id)
    if not test_post_db: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")                 # for writing the 404 we can use `status` in fastapi
        # response.status_code = status.HTTP_404_NOT_FOUND # 404 # if my post is not find then response should be 404 (it meaan sthat page not found)
        # return {'message': f"post with id:{id} was not found"}
    # doing all these  # we can do this message instead of putting this message we can use inbuilt expection which is html exception. it autmactially raise the http error to do this we have to impor the HTTpException(status_code=statu.htt404not found ,details = f"post not found")
    return test_post_db


#Deteting the specific post
@app.delete('/posts/{id}',status_code=status.HTTP_204_NO_CONTENT) #,status_code=status.HTTP_204_NO_CONTENT
def delete_post(id:int,response:Response,db:Session=Depends(get_db)):
    #post  = find_post(id)
    # cursor.execute(
    # "DELETE FROM posts WHERE id = %s RETURNING *",
    # (id,),)  # ✅ Note the comma! This makes it a tuple


    # deleted_post = cursor.fetchone()
    # conn.commit()

    # # print(post)
    # print(my_posts)
    deleted_post = db.query(models.Post).filter(models.Post.id == id)

    if not deleted_post.first(): 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    #my_posts.remove(deleted_post)
    #
    # return Response(status_code=status.HTTP_204_NO_CONTENT)#{"Message": 'The post was successfully deleted'} # INSTEAD OF RETURING THIS MESSAGE WE CAN USE THE SATUS CODE FOR REAL TIME APPLICATONS 
    # we don't want send the data back likes post was succeful deleted for that we use Response 
    deleted_post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# For  Test process but not this way to Updating the specific post
# @app.put('/posts/{id}')
# def update_post(id:int):
#     post = find_post(id)
#     post['title']='Windows'
#     post['content'] = 'The version is 11.1'
#     return {'message': f"The post is updated having this specific id:{id}"}



#updatin the specific post
@app.put('/posts/{id}')
def update_post(id:int,post:Post,db:Session=Depends(get_db)): # actually this is receive from the frontend so that we need schema like as creating the post. so here we are updating same stucture data so we can use post schema
    # print(post.title)
    # cursor.execute(
    #     "UPDATE posts SET title = %s, content = %s WHERE id = %s RETURNING *;",
    #     (post.title, post.content, id)
    # )
    # update_post = cursor.fetchone()
    # conn.commit()
    # # post_from_mypost = find_post(id)
    # # if not post_from_mypost:
    # #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    # print(post)
    # # post_from_mypost['title'] = post.title
    # # post_from_mypost['content']  = post.content
    # index = find_index_post(id)
    # if index==None:
    #      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    # print(post)
    # post_dict = post.dict()
    # post_dict['id'] = id
    # print('-------')
    # print(post_dict)
    # my_posts[index] = post_dict
    update_query = db.query(models.Post).filter(models.Post.id==id)
    update_post = update_query.first()
    if update_post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    update_query.update(post.dict(),synchronize_session=False) #post schema here post it look like this one {'title':'updated title','content':'updated content'}
    db.commit()
    return {'message': update_query.first()}

