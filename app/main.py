from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import Base, engine
from app import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Help Desk API", lifespan=lifespan)

@app.get('/')
async def homepage():
    return 'Hello Worlds!'

@app.get('/health')
def health():
    return {"status" : "ok"}
