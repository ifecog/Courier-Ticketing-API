from sqlalchemy.orm import Session
from uuid import UUID

from app.models import Ticket, TicketComment, TicketStatus
from app.schemas.admin import TicketUpdate, AdminCommentCreate


def get_ticket(db: Session, ticket_id: UUID):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def get_all_tickets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Ticket).order_by(Ticket.created_at.desc()).offset(skip).limit(limit).all()


def get_all_tickets_by_status(db: Session, status: TicketStatus, skip: int = 0, limit: int = 100):
    return db.query(Ticket).filter(Ticket.status == status).order_by(Ticket.created_at.desc()).offset(skip).limit(limit).all()


def update_ticket(db: Session, ticket: Ticket, update_data: TicketUpdate):
    allowed_fields = {"status"}
    for key, value in update_data.dict(exclude_unset=True).items():
        if key in allowed_fields:
            setattr(ticket, key, value)
    db.commit()
    db.refresh(ticket)
    return ticket


def add_comment_admin(db: Session, ticket_id: UUID, comment_data: AdminCommentCreate):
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

