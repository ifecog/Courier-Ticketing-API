from fastapi import HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.models import Ticket, TicketComment, TicketStatus
from app.schemas.ticket import TicketCreate, TicketUpdate, TicketCommentCreate


def create_ticket(db: Session, ticket_data: TicketCreate):
    existing = db.query(Ticket).filter(
        Ticket.user_phone == ticket_data.user_phone,
        Ticket.status != TicketStatus.CLOSED
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="You already have an open ticket. Please wait for it to be resolved before creating another."
        )

    ticket = Ticket(**ticket_data.dict())
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def get_ticket(db: Session, ticket_id: UUID):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def get_all_tickets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Ticket).order_by(Ticket.created_at.desc()).offset(skip).limit(limit).all()


def get_tickets_by_phone(db: Session, phone: str):
    return db.query(Ticket).filter(Ticket.user_phone == phone).order_by(Ticket.created_at.desc()).all()


def update_ticket(db: Session, ticket: Ticket, update_data: TicketUpdate):
    allowed_fields = {"status"}
    for key, value in update_data.dict(exclude_unset=True).items():
        if key in allowed_fields:
            setattr(ticket, key, value)
    db.commit()
    db.refresh(ticket)
    return ticket


def get_latest_open_ticket_by_phone(db: Session, phone: str):
    return db.query(Ticket).filter(
        Ticket.user_phone == phone,
        Ticket.status != TicketStatus.CLOSED
    ).order_by(Ticket.created_at.desc()).first()



def add_comment(db: Session, ticket_id: UUID, comment_data: TicketCommentCreate):
    comment = TicketComment(
        ticket_id=ticket_id,
        **comment_data.dict()
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


def get_comments_for_ticket(db: Session, ticket_id: UUID) :
    return db.query(TicketComment).filter(TicketComment.ticket_id == ticket_id).order_by(TicketComment.created_at.asc()).all()
