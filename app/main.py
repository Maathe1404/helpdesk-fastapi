from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import Base, engine
from app import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Help Desk API", lifespan=lifespan)

from app.routers.users import users_router
from app.routers.auth import auth_router
from app.routers.tickets import tickets_router
app.include_router(users_router)
app.include_router(auth_router)
app.include_router(tickets_router)

@app.get('/')
async def homepage():
    return 'Hello Worlds!'

@app.get('/health')
def health():
    return {'status' : 'ok'}
