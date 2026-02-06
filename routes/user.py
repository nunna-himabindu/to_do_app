from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form,APIRouter
import model,schemas,utils,oauth2
from database import Base,get_db,engine
from sqlalchemy.orm import Session

router=APIRouter(tags=["users"])
@router.put("/user/password_corrector")  # all the passwords are hashes here 
def hash_all_passwords(
    db: Session = Depends(get_db)
):
    users = db.query(model.user).all()
    for user in users:
        if not user.password.startswith("$2b$"):  # condiition for the checking allready hashes ones or not 
            user.password = utils.hash_password(user.password)

    db.commit()
    return {"message": "Passwords hashed successfully"}

@router.get("/user/read",response_model=list[schemas.get_info])
def you(db:Session=Depends(get_db)):
    post=db.query(model.user).all()
    if post ==None:
        return "the table is empty"
    return post
@router.post("/user/write",response_model=schemas.usercreat)
def info(post:schemas.get_info,db:Session=Depends(get_db)):
    #post.password=utils.hash_password(post.password)
    data = post.dict()
    if "password" in data:
       data["password"] = utils.hash_password(data["password"])
    new=model.user(**data)
    db.add(new)
    db.commit()
    db.refresh(new)
    return new
@router.put("/user/{id}",response_model=schemas.usercreat)
def up(id:int,post:schemas.userinfo,db:Session=Depends(get_db)):
    query=db.query(model.user).filter(model.user.id==id).update(post.dict())
    if query==0:
        return "the id not not found in the dataser"
    db.commit()
    g=db.query(model.user).filter(model.user.id==id).first()
    return g
@router.delete("/users/{id}")
def dd(id:int,db:Session=Depends(get_db)):
    new=db.query(model.user).filter(model.user.id==id).first()
    if new==None:
        return "that id id not present in th erelation"
    db.delete(new)
    db.commit()
    return "sucessfully deleted that user"
@router.get("/user/login/{id}")   #here login credientials 
def info(id:int,db:Session=Depends(get_db)):
    name="revanth"
    passed="revanth78"
    query=db.query(model.user).filter(model.user.id==id).first()
    print(query)
    verify=utils.verify_password(passed,query.password)
    if verify:
        return "succesfuly login"
    else:
        return "login failed --- pls try again"
@router.get("/user/password_corrector")
def word(db:Session=Depends(get_db)):
    query=db.query(model.user).all()
    for i in query:
        i.password=utils.hash_password(i.password)
    db.commit()
    return "succesfully hashed all the passwords"

    
