from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form,APIRouter
import model,schemas,utils,oauth2
from database import Base,get_db,engine
from sqlalchemy.orm import Session
from oauth2 import get_current_user
from collections import defaultdict
from typing import List
## sucessfully completed 
import schemas
router=APIRouter(prefix="/comment",tags=["comments"])
@router.post("/post")
def create(com:schemas.comment_create,db:Session=Depends(get_db),current_user:int=Depends(get_current_user)):
    user_id=current_user.id # user id whoc wants to comment on the posts 
    post_id=com.post_id
    #prechecking thepost is exists or not 
    query=db.query(model.Post).filter(model.Post.id==post_id).first()
    #query for the adding post here 
    q=model.Comment(user_id=user_id,post_id=post_id,content=com.content)
    db.add(q)
    db.commit()
    #db.refresh()
    return "sucessfuly added the comment to the screen"
@router.put("/update/{id}")  # when a user create a multikple comments on the same post he canchoose that one 
def update(com:schemas.update,id:int,db:Session=Depends(get_db),current_user:int=Depends(get_current_user)):
    #updating the comment here 
    post_id=com.post_id
    user_id=current_user.id
    comment = (
    db.query(model.Comment)
    .filter(
        model.Comment.post_id == post_id,
        model.Comment.user_id == user_id,
        model.Comment.id==id
    )
    .first()
)
    if comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
            )

    comment.content = com.content
    db.commit()
    db.refresh(comment)

    return {"message": "Comment updated successfully"}
@router.delete("/delete/{id}")
def dele(id:int,db:Session=Depends(get_db),current_user:int=Depends(get_current_user)):
    q=db.query(model.Comment).filter(current_user.id==model.Comment.user_id,model.Comment.id==id).first()
    if q==None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="you didnt even sent any comment here"
        )
    db.delete(q)
    db.commit()
    return "you deleted the comment"
#just senn the the current user commnted post information 
@router.get("/read",response_model=List[schemas.get_comment])
def rr(db:Session=Depends(get_db),current_user:int=Depends(get_current_user)):
    user_id=current_user.id
    rows = (
        db.query(model.Post, model.Comment)
        .join(model.Comment, model.Post.id == model.Comment.post_id)
        .filter(model.Comment.user_id == user_id)
        .order_by(model.Post.id, model.Comment.created_at)
        .all()
    )

    result = defaultdict(lambda: {"post": None, "comments": []})

    for post, comment in rows:
        result[post.id]["post"] = post
        result[post.id]["comments"].append(comment)

    return list(result.values())



            

        