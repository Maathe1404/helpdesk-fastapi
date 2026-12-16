from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Ticket, User, Comment
from app.schemas import TicketCreate, TicketOut, TicketUpdate, CommentCreate, CommentOut
from app.auth import get_current_user, require_role

tickets_router = APIRouter(prefix='/tickets', tags=['tickets'])

@tickets_router.post('/', response_model=TicketOut, status_code=201)
def create_ticket(ticket_data: TicketCreate, session: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ticket = Ticket(
        title=ticket_data.title,
        description=ticket_data.description,
        priority=ticket_data.priority,
        owner_id=current_user.id
    )

    session.add(ticket)
    session.commit()
    session.refresh(ticket)

    return ticket

@tickets_router.get('/', response_model=list[TicketOut])
def get_tickets(
    status: str | None = None,
    priority: str | None = None,
    skip: int = 0,
    limit: int = 10,
    session: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tickets = session.query(Ticket)

    if current_user.role == 'cliente':
        tickets = tickets.filter(Ticket.owner_id == current_user.id)

    if status:
        tickets = tickets.filter(Ticket.status == status)

    if priority:
        tickets = tickets.filter(Ticket.priority == priority)

    tickets = tickets.offset(skip).limit(limit).all()

    return tickets

@tickets_router.get('/{id}', response_model=TicketOut)
def get_tickets_id(
    id: int,
    session: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    ticket = session.query(Ticket).filter(Ticket.id == id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket não encontrado!')
    if current_user.role == 'cliente' and ticket.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail='Você não tem permissão para acessar este ticket!')
    return ticket

@tickets_router.patch('/{id}', response_model=TicketOut)
def patch_tickets_id(
    id: int,
    ticket_data: TicketUpdate,
    session: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    ticket = session.query(Ticket).filter(Ticket.id == id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket não encontrado!')
    if current_user.role == 'cliente':
        if ticket.owner_id != current_user.id:
            raise HTTPException(status_code=403, detail='Você não tem permissão para alterar este ticket!')

        if ticket.status != 'aberto':
            raise HTTPException(status_code=403, detail='Só é possível editar tickets abertos!')

    update_data = ticket_data.model_dump(exclude_unset=True)
    if current_user.role == 'cliente':
        allowed_fields = ['title', 'description']
    else:
        allowed_fields = ['status', 'assigned_to_id']
    for field in update_data:
        if field not in allowed_fields:
            raise HTTPException(status_code=403, detail='Você não tem permissão para alterar este campo!')
    for field, value in update_data.items():
        setattr(ticket, field, value)
    session.commit()
    session.refresh(ticket)

    return ticket

@tickets_router.delete('/{id}', status_code=204)
def delete_ticket(
    id: int,
    session: Session = Depends(get_db),
    current_user: User = Depends(require_role('admin'))
):
    ticket = session.query(Ticket).filter(Ticket.id == id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket não encontrado!')
    session.delete(ticket)
    session.commit()
    return

@tickets_router.post('/{id}/comments', response_model=CommentOut, status_code=201 )
def comments_tickets(
    id: int,
    comment: CommentCreate,
    session: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    ticket = session.query(Ticket).filter(Ticket.id == id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket não encontrado!')
    if current_user.role == 'cliente':
        if current_user.id != ticket.owner_id:
            raise HTTPException(status_code=403, detail='Você não tem permissão para alterar este campo!')
    new_comment = Comment(
        ticket_id=ticket.id,
        author_id=current_user.id,
        text=comment.text
)
    session.add(new_comment)
    session.commit()
    session.refresh(new_comment)
    return new_comment

@tickets_router.get('/{id}/comments', response_model=list[CommentOut])
def get_ticket_comments(
    id: int,
    session: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    ticket = session.query(Ticket).filter(Ticket.id == id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket não encontrado!')
    if current_user.role == 'cliente':
        if current_user.id != ticket.owner_id:
            raise HTTPException(status_code=403, detail='Você não tem permissão para acessar essa opção!')
    comments = session.query(Comment).filter(Comment.ticket_id == ticket.id).all()
    return comments
