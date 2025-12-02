import os
from dotenv import load_dotenv

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from uuid import UUID

from app.models import TicketStatus
from app.crud.admin import (
    get_ticket as get_ticket_crud,
    get_all_tickets as get_all_tickets_crud,
    update_ticket as update_ticket_crud,
    add_comment_admin as add_comment_admin_crud,
    get_comments_for_ticket as get_comments_for_ticket_crud,
    get_all_tickets_by_status as get_all_tickets_by_status_crud,
    get_ticket_metrics as get_ticket_metrics_crud
)
from app.schemas.admin import (
    TicketUpdate,
    AdminCommentCreate,
)
from app.dependencies import get_db
from app.security import verify_api_key
from app.utils.emails import send_ticket_reply_email

load_dotenv()

router = APIRouter(
    prefix="/api/v1/admin/tickets",
    tags=["admin"],
    # dependencies=[Depends(verify_api_key)]
)

frontend_url = os.getenv("FRONTEND_URL")


@router.get("/")
def get_tickets(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(20, ge=1, le=100, description="Items per page"),
    status: Optional[TicketStatus] = Query(None),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * limit

    total, tickets = get_all_tickets_crud(db, skip, limit, status)

    pages = (total + limit - 1) // limit  # ceiling division

    message = (
        f"{status.title()} tickets retrieved successfully."
        if status else
        "All tickets retrieved successfully."
    )

    return {
        "status": "success",
        "message": message,
        "data": {
            "total": total,
            "page": page,
            "limit": limit,
            "pages": pages,
            "tickets": tickets
        }
    }


@router.get("/metrics")
def get_ticket_metrics(db: Session = Depends(get_db)):
    metrics = get_ticket_metrics_crud(db)

    return {
        "status": "success",
        "message": "Ticket metrics retrieved successfully.",
        "data": metrics
    }
    

@router.get("/{ticket_id}")
def get_ticket(ticket_id: UUID, db: Session = Depends(get_db)):
    ticket = get_ticket_crud(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return {
        "status": "success",
        "message": "Ticket retrieved successfully",
        "data": ticket
    }


@router.patch("/{ticket_id}")
def update_ticket_status(ticket_id: UUID, update: TicketUpdate, db: Session = Depends(get_db)):
    ticket = get_ticket_crud(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    updated = update_ticket_crud(db, ticket, update)
    return {
        "status": "success",
        "message": "Ticket updated successfully",
        "data": updated
    }


@router.post("/{ticket_id}/comments", status_code=status.HTTP_201_CREATED)
def add_admin_comment(ticket_id: UUID, comment: AdminCommentCreate, db: Session = Depends(get_db)):
    ticket = get_ticket_crud(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    if ticket.status == TicketStatus.OPEN:
        ticket.status = TicketStatus.IN_PROGRESS
        db.commit()
        db.refresh(ticket)
    
    comment_obj = add_comment_admin_crud(db, ticket_id, comment)
    
    frontend_url_full = f"{frontend_url}/{ticket_id}"
    
    send_ticket_reply_email(ticket.user_email, ticket.user_full_name, str(ticket.id), frontend_url_full)
    
    return {
        "status": "success",
        "message": "Comment added successfully",
        "data": comment_obj
    }


@router.get("/{ticket_id}/comments")
def get_comments(ticket_id: UUID, db: Session = Depends(get_db)):
    comments = get_comments_for_ticket_crud(db, ticket_id)
    if not comments:
        raise HTTPException(status_code=404, detail=f"There are no comments for the ticket with ticket ID {ticket_id}")
        
    return {
        "status": "success",
        "message": "Comments retrieved successfully",
        "data": comments
    }


