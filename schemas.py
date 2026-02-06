#in this we control the responses and the requests 
from pydantic import BaseModel,constr,EmailStr
from datetime import datetime
from typing import List
#takeing the response from the model 
class userinfo(BaseModel):
    #id:int
    name:str
    email:EmailStr
    password:str
    #created_at:datetime=datetime
class get_info(BaseModel):
    name:str
    email:EmailStr
    password:str
    class Config:
        omr_mode=True
class postbase(BaseModel):
    #id:int
    title:str
    content:str
    published:bool=True
    created_at:datetime=datetime.now()
    user_id:int=1
    #owner:get_info
class postcreat(postbase):
    pass
class postupdate(postbase):
    title:str
    content:str
    published:bool


#giving response to the user it is very incessary as a for every one 
class postsent(BaseModel):
    title:str   #this is the base of the returning queries 
    content:str
    id:int
    user_id:int
    
    class Config():
        orm_mode=True
class postsents(BaseModel):
    title:str   #this is the base of the returning queries 
    id:int
    owner:get_info    # whuch is the easy relation of posts and the owner 
    class Config():
        orm_mode=True

class usercreat(userinfo):
    pass

#responsive from the user 

class login_info(BaseModel):
    name:str
    email:EmailStr
    password:str
class token_data(BaseModel):
    acess_token:str
    type:str
class qr( BaseModel):
    token:str
class vote_here(BaseModel):
    post_id:int
    vote_dir:int=0
class vote_hist(BaseModel):
    post:postsents
    vote_count:int=0
    class Config():
        orm_mode=True
class comment_create(BaseModel):
    content:str
    post_id:int
class update(comment_create):
    pass
class comment_go(BaseModel):
    id:int
    content:str
    class Config():
        orm_mode=True
class get_comment(BaseModel):
    post:postsents
    comments:List[comment_go]
    class Config():
        orm_mode:True



