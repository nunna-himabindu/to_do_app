from jose import JWTError
from fastapi import FastAPI,HTTPException,Response,status,Depends,Request,Form,APIRouter
import model,schemas,utils,oauth2
from database import Base,get_db,engine
from config import setting
import qrcode
import base64
from io import BytesIO
from fastapi import APIRouter

router = APIRouter()
@router.post("/generate-qr")
def generate_qr(token:schemas.qr):
    qr = qrcode.make(token)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")

    qr_base64 = base64.b64encode(buffer.getvalue()).decode()
    return {
        "qr_code_base64": qr_base64
    }


@router.post("/qr-login")
def qr_login(token: str):
    try:
        payload = jwt.decode(token, setting.security_symbol, algorithms=[setting.algorithm])
        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return {
            "message": "Login successful",
            "user_id": user_id
        }


    except JWTError:
        raise HTTPException(status_code=401, detail="Token expired or invalid")

