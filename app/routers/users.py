from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import User
from app.database import get_db
from app.schemas import UserCreate, UserOut
from app.auth import hash_password

users_router = APIRouter(prefix="/users", tags=["users"])

@users_router.post("/account_create", status_code=201)
async def account_create(user_data: UserCreate, session: Session = Depends(get_db)):
    user = session.query(User).filter(User.email == user_data.email).first()
    if user:
        raise HTTPException(status_code=400, detail="E-mail do usuário já cadastrado!")
    else:
        user = User(
            name=user_data.name,
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
        )
        session.add(user)
        session.commit()
        return {"mensagem": "Conta criada com sucesso"}

@users_router.get("/{id}", response_model=UserOut)
async def get_user(id: int, session: Session = Depends(get_db)):
    user = session.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado!")
    else:
        return user


