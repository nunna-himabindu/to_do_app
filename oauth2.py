from datetime import datetime, timedelta
from jose import JWTError, jwt
from fastapi import HTTPException, status,Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from  database import get_db
import model
from config import setting
oauth2_schema=OAuth2PasswordBearer(tokenUrl="login")
credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)
SECRET_KEY =setting.security_symbol   # use env variable in real projects
ALGORITHM = setting.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = 30
def verify_access_token(token: str):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("user_id")
        print("the user must be present in the database ")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    return int(user_id)
def get_current_user(token:str =Depends(oauth2_schema),db:Session=Depends(get_db)):
    val= verify_access_token(token)
    query=db.query(model.user).filter(model.user.id==val).first()
    return query
    


def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


    
