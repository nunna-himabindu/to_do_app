#connecting the postgre database to the code 
from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form
from pydantic import BaseModel
from datetime import datetime,timezone
from sqlalchemy.orm import Session
from fastapi.templating import Jinja2Templates
from routes import user,posts,auth,qr_generator,votes,comments
from config import setting
from fastapi.middleware.cors import CORSMiddleware
#import psycopg2
import model,schemas,utils
from database import Base,get_db,engine
Base.metadata.create_all(bind=engine)
templates = Jinja2Templates(directory="templates")
'''conn=psycopg2.connect(
    host="localhost",
    user="postgres",
    database="fastapi",
    password="Hima@007"
)
cursor=conn.cursor()'''
# hadhing the passwords of the emails it was quite important for the security purpose 
#here the things done by the pltdiss
app=FastAPI(docs_url="/docs")
#these are the specialsed servers to interact 

origins = [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
]
#usage for this (connecting the frontend which is present another server wants to connect with the fastapi server)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)


app.include_router(user.router)
app.include_router(posts.router)
app.include_router(auth.router)
app.include_router(votes.router)
app.include_router(comments.router)
app.include_router(qr_generator.router)
@app.get("/sqlalchemy")
def hima(db: Session =Depends(get_db)):
    return {"details":"hai everyone here "}
# COMMANDS BY UDING THE ORM

#all the crud  operations on the use table 


##### COMMANDS BASED IN THE POSTGRC SQL (DIRECT CONNECTION )
'''
@app.get("/")
def hello():
    cursor.execute("select *from posts")
    post=cursor.fetchall()
    return {"details":post}
@app.get("/post")
def hai():
    cursor.execute("select title from posts where id<5")  # fetching the data 
    post=cursor.fetchall()
    return {"details":post}

@app.post("/posts")
def create_content(post:post):
    query="select id from posts"
    cursor.execute(query)
    p=cursor.fetchall()
    p=[i[0] for i in p]
    if post.id in p:
        raise HTTPException(
            status_code=status.HTTP_226_IM_USED,
            detail="THIS KEY IS ALREADY USED"
        )
    cursor.execute("insert into posts (id, title, content) values (%s,%s,%s)",(post.id,post.title,post.content))
    conn.commit()
    return {"details":"sucessfully completed"}

@app.put("/posts")
def updates(post:post):
    id=post.id
    cursor.execute("update posts set title=%s,content=%s where id=%s",(post.title,post.content,post.id))
    
    conn.commit()   
    return {"details":"sucessfully completed"}
@app.delete("/dele/{id}")
def dele(id:int):
    
    cursor.execute("delete from posts where id=%s",str(id))
    return {"details":"sucessfully deletd the row "}'''

