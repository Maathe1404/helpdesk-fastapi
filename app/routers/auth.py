from fastapi import APIRouter, Depends, HTTPException
from app.schemas import LoginSchema
from app.database import get_db
from sqlalchemy.orm import Session
from app.models import User
import bcrypt
from jose import jwt, JWTError
from datetime import datetime,timedelta, timezone
from app.config import settings

auth_router = APIRouter(prefix='/auth', tags=['auth'])

def token_create(id_usuario):
    expiration_date = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    dic_info = {'sub': str(id_usuario), 'exp': expiration_date}
    encoded_jwt = jwt.encode(dic_info, settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt

def login_authentication(email, senha, session):
    user = session.query(User).filter(User.email == email).first()
    if not user:
        return False
    else:
        if not bcrypt.checkpw(senha.encode("utf-8"), user.hashed_password.encode("utf-8")):
            return False

        return user

@auth_router.post('/login')
async def login(login_schema: LoginSchema, session: Session = Depends(get_db)):
    user = login_authentication(login_schema.email, login_schema.senha, session)
    if not user:
        raise HTTPException (status_code=401, detail='Usuário não encontrado ou credenciais inválidas!')
    else:
        access_token = token_create(user.id)
        return{
            'access_token': access_token,
            'token_type': 'Bearer'
        }