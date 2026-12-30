import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models import User, Ticket, Comment
from fastapi.testclient import TestClient
from app.main import app
from app.database import get_db
from sqlalchemy.pool import StaticPool
from app.auth import hash_password

engine = create_engine(
    'sqlite://',
    connect_args={'check_same_thread': False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with TestClient(app) as test_client:
        yield test_client

@pytest.fixture
def create_user():
    def _create_user(name, email, password, role):
        db = TestingSessionLocal()

        user = User(
            name=name,
            email=email,
            hashed_password=hash_password(password),
            role=role
        )

        db.add(user)
        db.commit()
        db.refresh(user)
        db.close()

        return user

    return _create_user

@pytest.fixture
def cliente_token(create_user, client):
    create_user(
        'Cliente Teste',
        'cliente@teste.com',
        '123456',
        'cliente'
    )

    response = client.post('/auth/login', json={
        'email': 'cliente@teste.com',
        'senha': '123456'
    })

    return response.json()['access_token']

@pytest.fixture
def tecnico_token(create_user, client):
    create_user(
        'Tecnico Teste',
        'tecnico@teste.com',
        '123456',
        'tecnico'
    )

    response = client.post('/auth/login', json={
        'email': 'tecnico@teste.com',
        'senha': '123456'
    })

    return response.json()['access_token']

@pytest.fixture
def admin_token(create_user, client):
    create_user(
        'Admin Teste',
        'admin@teste.com',
        '123456',
        'admin'
    )

    response = client.post('/auth/login', json={
        'email': 'admin@teste.com',
        'senha': '123456'
    })

    return response.json()['access_token']