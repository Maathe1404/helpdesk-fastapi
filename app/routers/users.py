from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import User
from app.database import get_db
from app.schemas import UserCreate, UserOut
from app.auth import hash_password
from app.auth import get_current_user
from app.auth import require_role

users_router = APIRouter(prefix='/users', tags=['users'])

@users_router.post("/account_create", status_code=201)
async def account_create(user_data: UserCreate, session: Session = Depends(get_db)):
    user = session.query(User).filter(User.email == user_data.email).first()
    if user:
        raise HTTPException(status_code=400, detail='E-mail do usuário já cadastrado!')
    else:
        user = User(
            name=user_data.name,
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
        )
        session.add(user)
        session.commit()
        return {'mensagem': 'Conta criada com sucesso'}

@users_router.get("/me", response_model=UserOut)
def get_user_me(current_user: User = Depends(get_current_user)):
    return current_user

@users_router.get('/{id}', response_model=UserOut)
async def get_user(id: int, session: Session = Depends(get_db)):
    user = session.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail='Usuário não encontrado!')
    else:
        return user

@users_router.get("/", response_model=list[UserOut])
def get_users(session: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    users = session.query(User).all()
    return users

@users_router.delete("/{id}")
def delete_user(id: int, session: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    user = session.query(User).filter(User.id == id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado!")

    session.delete(user)
    session.commit()

    return {"mensagem": "Usuário excluído com sucesso"}
