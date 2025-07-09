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
    get_all_tickets_by_status as get_all_tickets_by_status_crud
)
from app.schemas.admin import (
    TicketUpdate,
    AdminCommentCreate,
)
from app.dependencies import get_db
from app.security import verify_api_key

router = APIRouter(
    prefix="/api/v1/admin/tickets",
    tags=["admin"],
    dependencies=[Depends(verify_api_key)]
)


@router.get("/")
def get_all_tickets(db: Session = Depends(get_db)):
    tickets = get_all_tickets_crud(db)
    return {
        "status": "success",
        "message": "Tickets retrieved successfully",
        "data": tickets
    }


@router.get("/status")
def get_all_tickets_by_status(
    status: TicketStatus = Query(TicketStatus.OPEN),
    db: Session = Depends(get_db)
):
    tickets = get_all_tickets_by_status_crud(db, status)
    return {
        "status": "success",
        "message": f"{status.title()} tickets retrieved successfully",
        "data": tickets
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
def update_ticket(ticket_id: UUID, update: TicketUpdate, db: Session = Depends(get_db)):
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
    comment_obj = add_comment_admin_crud(db, ticket_id, comment)
    return {
        "status": "success",
        "message": "Comment added successfully",
        "data": comment_obj
    }


@router.get("/{ticket_id}/comments")
def get_comments(ticket_id: UUID, db: Session = Depends(get_db)):
    comments = get_comments_for_ticket_crud(db, ticket_id)
    return {
        "status": "success",
        "message": "Comments retrieved successfully",
        "data": comments
    }
