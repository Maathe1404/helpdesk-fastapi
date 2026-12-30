from app.database import Base
from sqlalchemy import Column, Integer, String, Boolean, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = 'users'
    id = Column('id', Integer, primary_key=True)
    name = Column('name', String, nullable=False)
    email = Column('email', String, unique=True, nullable=False)
    hashed_password = Column('hashed_password', String, nullable=False)
    role = Column('role', Enum('cliente', 'tecnico', 'admin', name='user_role'), default='cliente', nullable=False)
    is_active = Column('is_active', Boolean, default=True, nullable=False)
    created_at = Column('created_at', DateTime, default=datetime.now, nullable=False)

class Ticket(Base):
    __tablename__ = 'tickets'
    id = Column('id', Integer, primary_key=True)
    title = Column('title', String, nullable=False)
    description = Column('description', String, nullable=False)
    priority = Column('priority', Enum('baixa', 'media', 'alta', name='ticket_priority'), nullable=False)
    status = Column('status', Enum('aberto', 'em_andamento', 'resolvido', 'fechado', name='ticket_status'), default='aberto', nullable=False)
    owner_id = Column('owner_id', Integer, ForeignKey('users.id'), nullable=False)
    assigned_to_id = Column('assigned_to_id', Integer, ForeignKey('users.id'), nullable=True)
    created_at = Column('created_at', DateTime, default=datetime.now, nullable=False)
    updated_at = Column('updated_at', DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    owner = relationship('User', foreign_keys=[owner_id])
    assigned_to = relationship('User', foreign_keys=[assigned_to_id])

class Comment (Base):
    __tablename__ = 'comments'
    id = Column('id', Integer, primary_key=True)
    ticket_id = Column('ticket_id', Integer, ForeignKey('tickets.id'), nullable=False)
    author_id = Column('author_id', Integer, ForeignKey('users.id'), nullable=False)
    text = Column('text', String, nullable=False)
    created_at = Column('created_at', DateTime, default=datetime.now, nullable=False)
    ticket = relationship('Ticket')
    author = relationship('User')