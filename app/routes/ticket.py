from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List

from app.crud.ticket import (
    create_ticket as create_ticket_crud,
    get_tickets_by_phone as get_tickets_by_phone_crud,
    add_comment as add_comment_crud,
    get_comments_for_ticket as get_comments_for_ticket_crud,
    get_latest_open_ticket_by_phone as get_latest_open_ticket_by_phone_crud
)
from app.schemas.ticket import (
    TicketCreate,
    TicketOut,
    TicketCommentCreate,
    TicketCommentOut
)
from app.dependencies import get_db

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.post("/", response_model=TicketOut, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    return create_ticket_crud(db, ticket)


@router.post("/by-phone/{phone_number}/comments", response_model=TicketCommentOut)
def post_comment_by_phone(phone_number: str, comment: TicketCommentCreate, db: Session = Depends(get_db)):
    ticket = get_latest_open_ticket_by_phone_crud(db, phone_number)
    if not ticket:
        raise HTTPException(status_code=404, detail="No open ticket found for this phone number")
    return add_comment_crud(db, ticket.id, comment)


@router.get("/by-phone/{phone_number}", response_model=List[TicketOut])
def get_ticket_history_by_phone(phone_number: str, db: Session = Depends(get_db)):
    return get_tickets_by_phone_crud(db, phone_number)


@router.get("/by-phone/{phone_number}/comments", response_model=List[TicketCommentOut])
def get_comments_by_phone(phone_number: str, db: Session = Depends(get_db)):
    ticket = get_latest_open_ticket_by_phone_crud(db, phone_number)
    if not ticket:
        raise HTTPException(status_code=404, detail="No open ticket found for this phone number")
    return get_comments_for_ticket_crud(db, ticket.id)