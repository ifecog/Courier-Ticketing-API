from datetime import datetime, timedelta
from app.core.celery import celery_app
from app.dependencies import SessionLocal
from app.models import Ticket, TicketStatus


@celery_app.task
def auto_close_old_tickets():
    print("Running auto_close_old_tickets task...")
    db = SessionLocal()
    
    limit_time = datetime.utcnow() - timedelta(hours=48)
    # print(f"Checking tickets before {limit_time.isoformat()}")

    tickets = db.query(Ticket).filter(
        Ticket.status == TicketStatus.IN_PROGRESS,
        Ticket.updated_at <= limit_time
    ).all()

    print(f"Found {len(tickets)} ticket(s) to close.")

    for ticket in tickets:
        print(f"Closing ticket: {ticket.id}")
        ticket.status = TicketStatus.CLOSED
        db.add(ticket)

    db.commit()
    db.close()

    print(f"Closed {len(tickets)} ticket(s).")
    return f"Closed {len(tickets)} ticket(s)"
