from fastapi import  FastAPI, HTTPException, status, Response, Depends
import psycopg2
from psycopg2.extras import RealDictCursor
import time 
from sqlalchemy.orm import Session
from . import models, schemas
from .database import  get_db, engine

models.Base.metadata.create_all(bind=engine)



app = FastAPI()


while True:
    try:
        conn = psycopg2.connect(host = 'localhost', password = 'umair1122', user = 'postgres', dbname = 'postgres', cursor_factory = RealDictCursor )
        cursor = conn.cursor()
        print ('Conncetion successful')
        break
    except Exception as error:
        print ('Connectin to database failed', error)
        time.sleep(3)  

@app.get("/")
def read_root():
    return {"Hello": "Welcome to my api"}

@app.get('/sqlalchemy')
def check_posts(db: Session= Depends(get_db)):
    return {"Status": "Successfull"}

@app.get("/allposts")
def get_posts(db: Session= Depends(get_db)):
    try:
      '''cursor.execute("""SELECT * FROM posts""")
      posts= cursor.fetchall()
      return {"data": posts}'''
      posts= db.query(models.Post).all()
      return posts
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f'Error found: {e}')
        
# New Post

@app.post("/createpost")
def createposts(new_post: schemas.PostCreate, db: Session= Depends(get_db)):
    try:
        '''cursor.execute("""INSERT INTO posts (content) VALUES (%s) RETURNING * """, (new_post.content,))
        added_post= cursor.fetchall()
        conn.commit()
        return {"data": added_post}'''
        
        created_post= models.Post(**new_post.model_dump())
        db.add(created_post)
        db.commit()
        db.refresh(created_post)
        return created_post
    
    except Exception as e:
            conn.rollback()
            raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f'Error found: {e}') 
        
# Search a specific post

@app.get("/posts/{id}")
def get_post(id: int, db: Session= Depends(get_db)):
    try:
     specified_post= db.query(models.Post).filter(models.Post.id==id).first()
     
    except Exception as e:
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f'ERROR FOUND: {e}')
    return {"data": specified_post}

#Delete Operation 
@app.delete("/posts/{id}", status_code= status.HTTP_204_NO_CONTENT)
def deletepost(id: int, db: Session= Depends(get_db)):
    try:
        post_query= db.query(models.Post).filter(models.Post.id== id)
        if post_query.first() is None:
            raise HTTPException (status_code= status.HTTP_404_NOT_FOUND, detail= f'Post wil {id} is not found')
        post_query.delete(synchronize_session=False)
        db.commit()
        return Response (status_code= status.HTTP_204_NO_CONTENT)
    except Exception as e:
        raise HTTPException (status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f'Error found: {e}')    

#Update Post

@app.put("/posts/{id}")
def update_post(id: int, updated_post: schemas.PostCreate, db: Session= Depends(get_db)):
    try:
      query= db.query(models.Post).filter(models.Post.id==id)
      if query.first() is None:
          raise HTTPException (status_code= status.HTTP_404_NOT_FOUND, detail= f'Post wil {id} is not found')
      query.update(updated_post.model_dump(), synchronize_session = False)
      db.commit()
      return query
      
          
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f'Error found: {e}') 
    
    
    
@app.post("/users", status_code= status.HTTP_201_CREATED)
def create_user(user: schemas.Usercreate,db: Session= Depends(get_db)):
    created_user= models.User(**user.model_dump())
    db.add(created_user)
    db.commit()
    db.refresh(created_user)
    return created_user