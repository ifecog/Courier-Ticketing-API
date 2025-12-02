from fastapi import HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.models import Ticket, TicketComment, TicketStatus
from app.schemas.ticket import TicketCreate, TicketCommentCreate


def create_ticket(db: Session, ticket_data: TicketCreate):
    existing = db.query(Ticket).filter(
        Ticket.user_email == ticket_data.user_email,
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


def get_tickets_by_email(db: Session, email: str):
    return db.query(Ticket).filter(Ticket.user_email == email).order_by(Ticket.created_at.desc()).all()


def get_latest_open_ticket_by_email(db: Session, email: str):
    return db.query(Ticket).filter(
        Ticket.user_email == email,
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


