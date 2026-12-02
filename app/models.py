from app.database import Base
from sqlalchemy import Column, Integer, String, Boolean, Enum, DateTime
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column("id", Integer, primary_key=True)
    name = Column("name", String, nullable=False)
    email = Column("email", String, unique=True, nullable=False)
    hashed_password = Column("hashed_password", String, nullable=False)
    role = Column("role", Enum("cliente", "tecnico", "admin"), default="cliente", nullable=False)
    is_active = Column("is_active", Boolean, default=True, nullable=False)
    created_at = Column("created_at", DateTime, default=datetime.now, nullable=False)