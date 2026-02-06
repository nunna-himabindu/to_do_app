from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form,APIRouter
import model,schemas,utils,oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm  
from database import Base,get_db,engine
from sqlalchemy.orm import Session
#here 0auth2passwordrequestfrom takes values in the form of Form . so there is not need to attach base model to it 
router=APIRouter(tags=["authontication"])
@router.post("/login",response_model=schemas.token_data)
def hello(post:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    mail=post.username
    query=db.query(model.user).filter(model.user.email==mail).first()
    if query==None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="the email is not there "
        )
    veri=utils.verify_password(post.password,query.password)
    if veri:
        token=oauth2.create_access_token({"user_id":query.id})
        return {"acess_token":token,"type":"Bearer"}
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="user creditians is incorrect pls verify onece"
        )