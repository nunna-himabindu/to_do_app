from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form,APIRouter
import model,schemas,utils,oauth2
from database import Base,get_db,engine
from sqlalchemy import func
from sqlalchemy.orm import Session
from oauth2 import get_current_user
import schemas
from typing import List

router=APIRouter(prefix="/vote",tags=["votes"])
@router.post("/put") # generated code for the making the votes for the posts 
def voting(vote:schemas.vote_here,db:Session=Depends(get_db),current_user:int=Depends(get_current_user)):
    user_id=current_user.id
    post_id=vote.post_id
    query=db.query(model.vote).filter(model.vote.post_id==post_id , model.vote.user_id==user_id).first()
    if (vote.vote_dir==1):
        if query:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="you already likes this post "
            )
        new_post=model.vote(post_id=post_id,user_id=current_user.id)
        db.add(new_post)
        db.commit()
        return "sucessfully likes the story"
    else:
        if not query:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="you cant even like the post"
            )
        db.delete(query)
        db.commit()
        return "like removed by you"
@router.get("/get",response_model=List[schemas.vote_hist])
#@router.get("/get")
def getting(db:Session=Depends(get_db),limit:int=10,skip:int=0):
   # query=db.query(model.Post).join(model.vote,model.Post.id==model.votes.pots_id)
    query =(
    db.query(
        model.Post,
        func.count(model.vote.post_id).label("vote_count")
    )
    .outerjoin(
        model.vote,
        model.Post.id == model.vote.post_id
    )
    .group_by(model.Post.id).limit(limit).offset(skip)     # we can estimate how much data will appear on the screen 
    .all()
)
    #convert the sqlmodels to the norml dict formated here 

    print(query)
    return [{"post": post, "vote_count": vote_count}  
        for post, vote_count in query]  # naming conventions place a main role here 




