<!-- markdownlint-disable -->

### FAST API NOTES TO LEARN IT

- This time try to learn it more carefull way to build high end projects. like SAAS kind of applications.

![alt text](image-1.png)

```python
@app.post('/createposts')
def create_post():
    return {"message":'Successfully Create Post'}
```

- Actually we use POST method to send data to the API (SERVER), so to do that we need to send the data we can use postman for practice like in the body we can try to put the data to test our post method


- Suppose if we want to retrive the data how we can do that 

```python
@app.post('/createposts')
def create_post(payload:dict= Body(...)):
    print('printhing the payload',payload)
    return {"message":'Successfully Create Post'}
```
> Here all the feilds will extracts from the body and converted to a python dictionary and stored  varibale name    `payload `.

- we entered the data in postman body of the post request to test it. the output is below.
![alt text](image-2.png)


#### why we need schema
- Some time pain to get all the values from the body 
- the client can send whatever data they want
- The data isn't validated
- we ultimately want to force the client to send data in a schema that we 
expect

- suppose if the user send data whatever then we unable to handle. we need specific data from the user. how to do that for that we have schema.

![alt text](image-3.png)

**In Schema we metion how the data will look like. we define what the data should look like the backend says like i expect the data will look iike this if you not providing that way the it will get error**


- `pydantic` -> We use pydentic how the schema will look like.


- the api will expect the data to create post like title:str, contenet:str , categroy , Bool, .. we don't need other data we expect the data from the user like this. we don't need other piece of the data.
![alt text](image-5.png)

![alt text](image-4.png)

![alt text](image-6.png)
![alt text](image-7.png)



```python
@app.post('/createposts')
def create_post(new_post:Post): # how the data look like
    print(new_post)  
    print('Title',new_post.title)
    print('published value', new_post.published)
    print(new_post.rating)
    return {"New_Post": f"Title of the post {new_post.title} Content: {new_post.content} Published : {new_post.published} "} 
```

### CRUD
![alt text](image-8.png)



- **To manipulate the response we need to import the response first**
## Retriving the specific post
 for writing the 404 we can use `status` in fastapi
 # 404 # if my post is not find then response should be 404 (it meaan sthat page not found)
```python
@app.get("/posts/{id}")
def get_post( id:int,response: Response): # to manipulate the response
    print(id)
    post = find_post(id)
    if not post:                   # for writing the 404 we can use `status` in fastapi
        response.status_code = status.HTTP_404_NOT_FOUND # 404 # if my post is not find then response should be 404 (it meaan sthat page not found)
    return post
```


```python

## Retriving the specific post
@app.get("/posts/{id}",status_code=status.HTTP_201_CREATED) # for changing the status code we can use status+code = status.HTTP_201_CREATED)
def get_post( id:int,response: Response): # to manipulate the response
    print(id)
    post = find_post(id)
    if not post: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")                 # for writing the 404 we can use `status` in fastapi
        # response.status_code = status.HTTP_404_NOT_FOUND # 404 # if my post is not find then response should be 404 (it meaan sthat page not found)
        # return {'message': f"post with id:{id} was not found"}
    # doing all these  # we can do this message instead of putting this message we can use inbuilt expection which is html exception. it autmactially raise the http error to do this we have to impor the HTTpException(status_code=statu.htt404not found ,details = f"post not found")
    return post
```


- we can change the default status codes for different routes example like for specific path here `@app.get("/posts/{id}",status_code=status.HTTP_201_CREATED)
`
```python
#Deteting the specific post
@app.delete('/posts/{id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,response:Response):
    post  = find_post(id)
    # print(post)
    # print(my_posts)
    my_posts.remove(post)
    return {"Message": 'The post was successfully deleted'}
```
- If you want see the return messages then remove the specific status codes in the routes. if not you can see when the routes exutes succussfully then it shows like the status if it shows display edge of post man like (204 no_content) it means the route and the post is delete(above code)

![alt text](image-9.png)

output
![alt text](image-10.png)


```python 
# For  Test process but not this way to Updating the specific post
# @app.put('/posts/{id}')
# def update_post(id:int):
#     post = find_post(id)
#     post['title']='Windows'
#     post['content'] = 'The version is 11.1'
#     return {'message': f"The post is updated having this specific id:{id}"}

@app.put('/posts/{id}')
def update_post(id:int,post:Post): # actually this is receivin from the frontend so that we need schema like as creating the post. so here we are updating same stucture data so we can use post schema
    print(post.title)
    post_from_mypost = find_post(id)
    post_from_mypost['title'] = post.title
    post_from_mypost['content']  = post.content
    return {'message': "updated post"}
```
> Note:- # actually this is receivin from the frontend so that we need schema like as creating the post. so here we are updating same stucture data so we can use post schema

```python
#updatin the specific post
@app.put('/posts/{id}')
def update_post(id:int,post:Post): # actually this is receivin from the frontend so that we need schema like as creating the post. so here we are updating same stucture data so we can use post schema
    print(post.title)
    post_from_mypost = find_post(id)
    if not post_from_mypost:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    post_from_mypost['title'] = post.title
    post_from_mypost['content']  = post.content
    return {'message': "updated post"}
```
- **This is Actuall Method**
```python
#updatin the specific post
@app.put('/posts/{id}')
def update_post(id:int,post:Post): # actually this is receivin from the frontend so that we need schema like as creating the post. so here we are updating same stucture data so we can use post schema
    print(post.title)
    # post_from_mypost = find_post(id)
    # if not post_from_mypost:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    print(post)
    # post_from_mypost['title'] = post.title
    # post_from_mypost['content']  = post.content
    index = find_index_post(id)
    if index==None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    print(post)
    post_dict = post.dict()
    post_dict['id'] = id
    print('-------')
    print(post_dict)
    my_posts[index] = post_dict
    return {'message': "updated post"}
```

psycopg2 is a PostgreSQL database adapter for Python.

It allows Python programs to:
Connect to PostgreSQL
Execute SQL queries
Insert / Update / Delete data
Fetch records
Handle transactions
Work with PostgreSQL data types

👉 In simple words:
psycopg2 = Bridge between Python and PostgreSQL

<h3 style="color: green;">Database Connection</h3>

```python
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
```

>Note :- Here wer are giving all our data like credentials like passwd or database to avoid that issue we use .env varibale in the production level right its okey to learn.

- **Database Connection and inserting things**
```python
@app.post('/posts')
def create_posts(post:Post):
    # post_dict = post.dict()
    # post_dict['id'] = randrange(0,100000)
    # my_posts.append(post_dict)
    # print(post)
    # print('---------------')
    # print(my_posts)
    #cursor.execute("""insert into post (title,content,published) values(%s, %s, %s) returning * """,(post.title,post.content,post.published))
    cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,(post.title,post.content,post.published))
    new_post_db = cursor.fetchone()
    conn.commit()
    return {'data':new_post_db}
```

- **Fetching and getting individual post from the database**
```python
## Retriving the specific post
@app.get("/posts/{id}",status_code=status.HTTP_201_CREATED)
def get_post( id:int,response: Response): # to manipulate the response
    print(id)
    #cursor.execute('''select * from posts where id = 1''')
    cursor.execute( # This one is work with exact id i mean getting specif post from the database my id values from the path parameters
    "SELECT * FROM posts WHERE id = %s",
    (id,)   # tuple (very important comma)
)
    test_post_db = cursor.fetchone()
    #post = find_post(id)
    if not test_post_db: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")                 # for writing the 404 we can use `status` in fastapi
        # response.status_code = status.HTTP_404_NOT_FOUND # 404 # if my post is not find then response should be 404 (it meaan sthat page not found)
        # return {'message': f"post with id:{id} was not found"}
    # doing all these  # we can do this message instead of putting this message we can use inbuilt expection which is html exception. it autmactially raise the http error to do this we have to impor the HTTpException(status_code=statu.htt404not found ,details = f"post not found")
    return test_post_db
```


- **Deteting individual post from the database**
```python
#Deteting the specific post
@app.delete('/posts/{id}',status_code=status.HTTP_204_NO_CONTENT) #,status_code=status.HTTP_204_NO_CONTENT
def delete_post(id:int,response:Response):
    #post  = find_post(id)
    cursor.execute(
    "DELETE FROM posts WHERE id = %s RETURNING *",
    (id,),)  # ✅ Note the comma! This makes it a tuple


    deleted_post = cursor.fetchone()
    conn.commit()

    # print(post)
    # print(my_posts)
    
    if not deleted_post: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found")
    #my_posts.remove(deleted_post)
    return Response(status_code=status.HTTP_204_NO_CONTENT)#{"Message": 'The post was successfully deleted'} # INSTEAD OF RETURING THIS MESSAGE WE CAN USE THE SATUS CODE FOR REAL TIME APPLICATONS 
    # we don't want send the data back likes post was succeful deleted for that we use Response 
```

- **Updating individual post in the database**
```python
#updatin the specific post
@app.put('/posts/{id}')
def update_post(id:int,post:Post): # actually this is receive from the frontend so that we need schema like as creating the post. so here we are updating same stucture data so we can use post schema
    print(post.title)
    cursor.execute(
        "UPDATE posts SET title = %s, content = %s WHERE id = %s RETURNING *;",
        (post.title, post.content, id)
    )
    update_post = cursor.fetchone()
    conn.commit()
    # post_from_mypost = find_post(id)
    # if not post_from_mypost:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    print(post)
    # post_from_mypost['title'] = post.title
    # post_from_mypost['content']  = post.content
    index = find_index_post(id)
    if index==None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} was not found") 
    # print(post)
    # post_dict = post.dict()
    # post_dict['id'] = id
    # print('-------')
    # print(post_dict)
    # my_posts[index] = post_dict
    return {'message': update_post}
```



### ORM (SQL ALchemy)
![alt text](image-11.png)

- we are doing all the code for the note see the written notes. like models.py and database.py

- `db: Session = Depends(get_db)` means FastAPI uses dependency injection to call `get_db()`, create a new database session (`SessionLocal()`), inject that session into the `db` variable for the current request, and automatically close it after the request is completed.

- **Testing like gettin posts**
```python
#Testing the sqlalchemy
@app.get("/sqlalchemy")
def test_posts(db: Session = Depends(get_db)): #`db: Session = Depends(get_db)` means FastAPI uses dependency injection to call `get_db()`, create a new database session (`SessionLocal()`), inject that session into the `db` variable for the current request, and automatically close it after the request is completed.
    posts = db .query(models.Post).all()
    return {'Status': posts}
```
![alt text](image-12.png)

- **Geting post using Sqlalchemy**
```python
@app.get('/posts') #using the sqlalchemy database session connecition
def get_posts(db: Session = Depends(get_db)):
    #cursor.execute("""select * from posts""")
    #db_posts = cursor.fetchall()
    #print(db_posts)
    db_posts = db.query(models.Post).all()
    return { "data": db_posts}
```


- **Creating Post using Sqlalchemy  db**
```python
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
    new_post_db = models.Post(title=post.title,content=post.content,published=post.published) # creating the new post with sql alchemy
    db.add(new_post_db)
    db.commit()
    db.refresh(new_post_db)
    return {'data':new_post_db}
```

- some times we have lot of entries in model(table) to create post some time we need to retrive all the column so it hard to do that insteadl of we use this code when we are creating the post 
```bash
post = post.dict()
#print(**post.dict()) # justprinting it unpack the all fields this line getting error
new_post_db = models.post(**post.dict())
db.add(new_post_db)
db.commit()
db.refresh(new_post_db)
```
- **Retriving the specific post with sql alchemy**
```python
## Retriving the specific post with sql alchemy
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
```
- Deleting the specific post with sql alchemy from db
```python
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
```

- **Updating  the specific post with sql alchemy from db**
```python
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

```

`db: Session = Depends(get_db)` is used to automatically give a database session to your FastAPI route.

* `Session` is used to talk to the database (query, insert, update, delete).
* `get_db()` creates a new database session.
* `Depends(get_db)` tells FastAPI to run `get_db()` before the function.
* FastAPI passes the session to `db`.
* After the request finishes, the session is automatically closed.

It keeps the code clean and manages the database safely.


- **Response pydentic model** schema with the excuteion code in the rotues --> how the data should send back to user or frontend

```python
#response model schemas in a Post class
# pydentic model for the response the data send back to the user
class Post(BaseModel):
    title:str
    content: str
    published: bool

    class Config:
        orm_mode = True


```
✅ **Why we use `Config` with `orm_mode = True` (Pydantic v1)**

* FastAPI returns SQLAlchemy ORM objects
* Pydantic normally expects a dictionary
* `orm_mode = True` allows Pydantic to read ORM objects
* Lets us return `db.query(...).first()` directly
* Prevents response validation errors

🔥 **Simple meaning:**
It allows response models to work with database objects, not just dicts.



```python
# Examples
## this code is for the response_model refer
@app.post('/ourposts',status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db)):
    new_posts = models.Post(**post.dict())
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    return new_posts

## Getting the posts from the our database
@app.get('/ourposts',status_code=status.HTTP_200_OK,response_model=schemas.Post)
def get_posts(db:Session = Depends(get_db)):
    db_posts = db.query(models.Post).all()
    return db_posts

```
```
## Getting the posts from the our database
@app.get('/ourposts',status_code=status.HTTP_200_OK,response_model=schemas.Post)
def get_posts(db:Session = Depends(get_db)):
    db_posts = db.query(models.Post).all()
    return db_posts
```
for the `get` method if we use response model 

✅ **Why ResponseValidationError happens**

* `.all()` returns a list of objects
* But `response_model=Post` expects a single object
* So FastAPI validation fails
* List ≠ Single model

✅ **How to fix**

* Use `response_model=List[Post]` when returning multiple records
* Use `response_model=Post` when returning single record

🔥 **Simple rule:**
`.all()` → `List[Model]`
`.first()` → `Model`


* You are using **Pydantic v2**
* In v2, `orm_mode` was renamed to `from_attributes`
* Using `orm_mode` shows a warning
* Replace it with `from_attributes = True`


- **Hashing the passwords**
- for this we need to install a library with that in tha api route we can make it into hashing
look at the code below to get more clarity
- for the hasing paswrod we can create funtion in a util.py to resue it and code looks more clener way.
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash(password:str):
    return pwd_context.hash(password)
```
- see our main.py files have all of the data see i just to create separerte routes for the each work. example: for post task post.py for users user.py like that from th main.py  i can accces it by createing a 
router = APIroutes() in the separation files and importing that into main.py and in main.py we can use `app.include_router(posts.router)`
`app.include_router(users.router)` to access that files run safely#like that

- some we use more routes right for example we use more routs for post /post, /post/id , for everytmethod we used this kind of . here is okey but in futue we get more route to aboid that issue we can put prefix in the router = APIroute(prefix="/posts) like this same for all other router files.

- for posts and users here we are same almost same path so in future may it will meesy instead of that we keep prefix in the APIroutes(prefix=<name>) to that 

```
router = APIRouter(prefix='/ourposts')



## Creating the post in the database
@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db)):
    new_posts = models.Post(**post.dict())
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    return new_posts #{'OurPost':new_posts}
```

- Grouping all the same kind of routes like for crud operations for the post so posts routes are at one place. user at once i mean we can group them so that it will easy to do this we need to pass varibale in to the APIroutes --> `router = APIRouter(prefix='/ourposts',tags=['Posts'])`
![alt text](image-13.png)

- ***JWT TOKEN AUTHENTICATION**
> 
    JWT (JSON Web Token) authentication is a secure method used to verify users in a FastAPI application. Instead of storing user sessions on the server, JWT uses a token-based system. When a user logs in with a username and password, the server verifies the credentials and generates a token. This token is then sent back to the user.

    For future requests, the user includes the token in the request header using the format `Authorization: Bearer <token>`. The server verifies the token before allowing access to protected routes. The token contains user information, an expiration time, and a digital signature to ensure security.

    JWT authentication is stateless, scalable, and widely used in modern web APIs. It allows secure communication between the client and server without storing session data in the database.
![alt text](image-14.png)
![alt text](image-15.png)
![alt text](image-16.png)

---
> **Login**
```python
from fastapi import APIRouter,Depends, status, HTTPException,Response
from ..database import get_db
from sqlalchemy.orm import Session
from .. import schemas, models,utils



router = APIRouter(tags=['Authentication'])

@router.post('/login')
def login(user_credentials:schemas.UserLogin,db:Session=Depends(get_db)):
    user = db.query(models.User).filter(models.User.email==user_credentials.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")
    if not utils.verify(user_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")
    
    # create a token

    # return toke
    
    return {'message':'example token'}
```
- for authentication and create jwt toke i can create a new file oauth.py
- `pip install python-jose[cryptography]` to create the token

Absolutely ✅ — here’s your **login route explained in a split, easy-to-copy format** for notes:

---

# **FastAPI Login Route (JWT Authentication)**

---

## **1️⃣ Route Definition**

```python
@router.post('/login')
def login(
    user_credentials: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
```

* **Purpose:** Handle user login
* `OAuth2PasswordRequestForm` → parses form data (`username` & `password`)
* `db: Session = Depends(get_db)` → injects database session

---

## **2️⃣ Fetch User from Database**

```python
user = db.query(models.User).filter(models.User.email == user_credentials.username).first()
```

* Look for user by **email** (mapped from `username` field in form)
* If user not found → raise error:

```python
if not user:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Credentials")
```

---

## **3️⃣ Verify Password**

```python
if not utils.verify(user_credentials.password, user.password):
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Credentials")
```

* `utils.verify()` → checks plain password against hashed password in DB
* Invalid password → raises 404

---

## **4️⃣ Create JWT Access Token**

```python
access_token = oauth2.create_access_token(data={'user_id': user.id})
```

* Payload: `{'user_id': user.id}`
* Signed with **SECRET_KEY**
* Expiration handled in `oauth2.py`

---

## **5️⃣ Return Token to Client**

```python
return {
    'access_token': access_token,
    "token_type": "bearer"
}
```

* Frontend receives JWT token
* Use in Authorization header for protected routes:

```
Authorization: Bearer <JWT_TOKEN>
```

---

## **6️⃣ Key Points**

1. **OAuth2PasswordRequestForm**

   * Standard FastAPI form parser for login
   * Fields: `username` and `password`

2. **Database Check**

   * Query user by email
   * Raise error if not found

3. **Password Verification**

   * Securely compare hashed passwords

4. **JWT Token Creation**

   * Encodes `user_id`
   * Returns `access_token` and `token_type`

5. **Security Tip**

   * Always use HTTPS in production

---

Perfect! Let’s go **step by step** to understand your `oauth2.py` file and how it works with your login route. At the end, I’ll summarize **both files (`auth.py` + `oauth2.py`) and what they do together**.

---

# **1️⃣ Imports and OAuth2 Schema**

```python
from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from fastapi import status, HTTPException, Depends
from . import schemas
```

* `jwt` → encode/decode JWT tokens
* `JWTError` → handles errors in token verification
* `OAuth2PasswordBearer` → FastAPI dependency to extract token from `Authorization` header
* `Depends` → FastAPI dependency injection

```python
oauth2_schema = OAuth2PasswordBearer(tokenUrl='login')
```

* This tells FastAPI:

  > “The login URL is `/login` and clients will send Bearer tokens there.”
* Any route using `Depends(oauth2_schema)` will expect **Authorization: Bearer `<token>`**

---

# **2️⃣ Config Constants**

```python
SECRET_KEY = "9f7d3b8c2e4a6f1d0a5c9b7e3f2d8c6a4b1e7f9d3c6a8b2e1f4d7c9a6b3e5f1"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
```

* `SECRET_KEY` → used to sign tokens (must be secret in production)
* `ALGORITHM` → encryption algorithm for JWT (`HS256`)
* `ACCESS_TOKEN_EXPIRE_MINUTES` → token expiration time (30 min)

---

# **3️⃣ Create Access Token**

```python
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp': expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
```

* `data` → payload for JWT, e.g., `{'user_id': user.id}`
* Adds expiration field: `'exp'`
* Encodes payload using secret and algorithm
* Returns **JWT token string**

---

# **4️⃣ Verify Access Token**

```python
def verify_access_token(token: str, credentials_exception):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)
        id: str = payload.get('user_id')

        if id is None:
            raise credentials_exception
        token_data = schemas.TokenData(id=id)
    except JWTError:
        raise credentials_exception
    
    return token_data
```

* Decodes JWT using `SECRET_KEY` and `ALGORITHM`
* Extracts `user_id` from payload
* If missing → raise `HTTPException` (401 Unauthorized)
* Returns **TokenData schema** (can be used to get current user)

---

# **5️⃣ Get Current User Dependency**

```python
def get_current_user(token: str = Depends(oauth2_schema)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    return verify_access_token(token, credentials_exception)
```

* This is a **FastAPI dependency**
* Pulls JWT token from Authorization header via `oauth2_schema`
* Calls `verify_access_token` to check token validity
* Returns `TokenData` with `user_id`
* Can be injected into protected routes:

```python
current_user: User = Depends(get_current_user)
```

---

# **6️⃣ How These Two Files Work Together**

### **auth.py**

* Handles **user login**
* Verifies email & password
* Calls `create_access_token` from `oauth2.py`
* Returns token to client:

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

### **oauth2.py**

* Handles **JWT creation and verification**
* `create_access_token()` → generates token
* `verify_access_token()` → validates token
* `get_current_user()` → extracts user info from token (used as dependency in protected routes)

---

# **7️⃣ Full Flow**

1. **User Login** (`auth.py /login`)

   * Submit credentials → check DB → generate JWT

2. **Client Receives JWT**

   * Store it locally (e.g., browser localStorage)

3. **Access Protected Route**

   * Send `Authorization: Bearer <token>`
   * Route dependency calls `get_current_user()`
   * Token is verified, user info returned

4. **Route Executes**

   * Example:

```python
@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
```

---

# ✅ **Summary Table**

| File          | Function              | Responsibility                                                                |
| ------------- | --------------------- | ----------------------------------------------------------------------------- |
| **auth.py**   | `/login` route        | Handles login, verifies credentials, calls `create_access_token`, returns JWT |
| **oauth2.py** | `create_access_token` | Creates signed JWT token with expiration                                      |
|               | `verify_access_token` | Validates token, extracts user_id, raises 401 if invalid                      |
|               | `get_current_user`    | Dependency for routes, returns current user info from token                   |

---
- get_current_user: int=Depends(oauth2.get_current_user)  by adding this  dependices to the any api if tell authenticated or not just see this.

```python
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db),user_id: int = Depends(oauth2.get_current_user)): 
    new_posts = models.Post(**post.dict()) 
    - this dependices will force  to login before creating the post


output:- upto here i tried buy putting this dependency in response body it showing the not authenticated
```

- sql alchemy doesnot allows to add extra columns like that new stuff. because when we try to do that sql is try to check whether the table is there or not if there it cannot touch that.
![alt text](image-17.png)