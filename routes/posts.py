from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form,APIRouter
import model,schemas,utils,oauth2
from database import Base,get_db,engine
from sqlalchemy.orm import Session
from oauth2 import get_current_user
router=APIRouter(prefix="/post",tags=["posts"])
@router.get("/sqlalchemy/read",response_model=list[schemas.postsents])
def read(db:Session=Depends(get_db),limit:int=10,skip:int=0):
    #we have to get the posts only which are created by the authorised users
    post=db.query(model.Post).limit(limit).offset(skip).all()  #the appearnce of the result 
    if len(post)==0:
        raise HTTPException(
            status_code=status.HTTP_204_NO_CONTENT,
            detail="there is no content here "
        )
    return post
@router.post("/sqlalchemy/write",response_model=schemas.postsent)
def write(post:schemas.postcreat,db: Session =Depends(get_db),current_user:int=Depends(get_current_user)):
    print(current_user)
    dd=post.dict()
    dd["user_id"]=current_user.id
    print(dd)
    query=model.Post(**dd)
    db.add(query)
    db.commit()
    db.refresh(query)
    return query
@router.delete('/sqlalchemy/{id}')
def dele(id:int,db: Session =Depends(get_db),current_user:int=Depends(get_current_user)):
    pd=db.query(model.Post).filter(model.Post.id==id).first()
    print(pd)
    if pd ==None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="THAT ID IS NOT PRESENT"
        )
    if pd.user_id==current_user.id:
        db.delete(pd)
        db.commit()
        return "sucessfully deleted"
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are not allowed to delete this post"
        )
    
@router.put("/sqlalchemy/{id}",response_model=schemas.postsent)
def up(id:int,post:schemas.postupdate,db:Session=Depends(get_db),user_id:int=Depends(get_current_user)):
    check=db.query(model.Post).filter(model.Post.id==id).first()
    dd=post.dict()
    dd["user_id"]=user_id.id
    if check.user_id==user_id.id:
        rows = db.query(model.Post).filter(model.Post.id == id).update(dd)
        print(user_id)
        if rows ==0:
            return "that id not present here"
        db.commit()
        db.refresh(check)
        return check
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are not allowed to delete this post"
        )


    
    
