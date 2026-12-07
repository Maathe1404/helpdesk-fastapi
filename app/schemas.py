from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime
    
    model_config = {"from_attributes": True}
    
class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    is_active: bool | None = None

class LoginSchema(BaseModel):
    email: str
    senha: str

    model_config = {"from_attributes": True}

class TicketCreate(BaseModel):
    title: str
    description: str
    priority: str

class TicketOut(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    status: str
    owner_id: int
    assigned_to_id: int | None
    created_at: datetime
    updated_at: datetime

class TicketUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    assigned_to_id: int | None = None

class CommentCreate(BaseModel):
    text: str

class CommentOut(BaseModel):
    id: int
    ticket_id: int
    author_id: int
    text: str
    created_at: datetime