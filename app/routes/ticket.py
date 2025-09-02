from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud.ticket import (
    create_ticket as create_ticket_crud,
    get_tickets_by_email as get_tickets_by_email_crud,
    add_comment as add_comment_crud,
    get_comments_for_ticket as get_comments_for_ticket_crud,
    get_latest_open_ticket_by_email as get_latest_open_ticket_by_email_crud
)
from app.schemas.ticket import (
    TicketCreate,
    TicketCommentCreate,
)
from app.dependencies import get_db
from app.models import TicketStatus
from app.security import verify_api_key
from app.utils.emails import open_ticket_email

router = APIRouter(
    prefix="/api/v1/tickets",
    tags=["tickets"],
    # dependencies=[Depends(verify_api_key)]
)


@router.post("/create", status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    new_ticket = create_ticket_crud(db, ticket)
    
    open_ticket_email(new_ticket.user_email, new_ticket.user_full_name, new_ticket.id)

    return {
        "status": "success",
        "message": "Ticket created successfully",
        "data": new_ticket
    }


@router.post("/{email}/comments")
def post_comment_by_email(email: str, comment: TicketCommentCreate, db: Session = Depends(get_db)):
    ticket = get_latest_open_ticket_by_email_crud(db, email)
    if not ticket:
        raise HTTPException(status_code=404, detail="No open ticket found for this email address")
    comment_obj = add_comment_crud(db, ticket.id, comment)
    return {
        "status": "success",
        "message": "Comment added successfully",
        "data": comment_obj
    }


@router.get("/{email}")
def get_ticket_history_by_email(email: str, db: Session = Depends(get_db)):
    tickets = get_tickets_by_email_crud(db, email)
    if not tickets:
        raise HTTPException(status_code=404, detail=f"No record of email {email}")
    
    return {
        "status": "success",
        "message": "Ticket history retrieved successfully",
        "data": tickets
    }
        

@router.get("/{email}/comments")
def get_comments_by_email(email: str, db: Session = Depends(get_db)):
    ticket = get_latest_open_ticket_by_email_crud(db, email)
    
    if not ticket:
        return {
            "status": "success",
            "message": "No open ticket found for this email address",
            "data": []
        }

    comments = get_comments_for_ticket_crud(db, ticket.id)

    return {
        "status": "success",
        "message": "Comments retrieved successfully",
        "data": comments
    }


@router.post("/{email}/close")
def close_ticket_by_email(email: str, db: Session = Depends(get_db)):
    ticket = get_latest_open_ticket_by_email_crud(db, email)
    if not ticket:
        raise HTTPException(status_code=404, detail="No open ticket found for this email address")

    ticket.status = TicketStatus.CLOSED
    db.commit()
    db.refresh(ticket)

    return {
        "status": "success",
        "message": "Ticket closed successfully",
        "data": ticket
    }