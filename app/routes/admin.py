from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List

from app.crud.ticket import (
    get_ticket as get_ticket_crud,
    get_all_tickets as get_all_tickets_crud,
    update_ticket as update_ticket_crud,
    add_comment as add_comment_crud,
    get_comments_for_ticket as get_comments_for_ticket_crud
)
from app.schemas.ticket import (
    TicketUpdate,
    TicketOut,
    TicketCommentCreate,
    TicketCommentOut
)
from app.dependencies import get_db

router = APIRouter(
    prefix="/admin/tickets",
    tags=["admin-tickets"]
)


@router.get("/", response_model=List[TicketOut])
def get_all_tickets(db: Session = Depends(get_db)):
    return get_all_tickets_crud(db)


@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: UUID, db: Session = Depends(get_db)):
    ticket = get_ticket_crud(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: UUID, update: TicketUpdate, db: Session = Depends(get_db)):
    ticket = get_ticket_crud(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return update_ticket_crud(db, ticket, update)


@router.post("/{ticket_id}/comments", response_model=TicketCommentOut, status_code=status.HTTP_201_CREATED)
def add_admin_comment(ticket_id: UUID, comment: TicketCommentCreate, db: Session = Depends(get_db)):
    ticket = get_ticket_crud(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return add_comment_crud(db, ticket_id, comment)


@router.get("/{ticket_id}/comments", response_model=List[TicketCommentOut])
def get_comments(ticket_id: UUID, db: Session = Depends(get_db)):
    return get_comments_for_ticket_crud(db, ticket_id)
