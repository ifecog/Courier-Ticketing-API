from datetime import datetime
from enum import Enum
import uuid

from sqlalchemy import Column, DateTime, Integer, String, Text, Enum as SqlEnum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class TicketStatus(str, Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

class SenderType(str, Enum):
    USER = "USER"
    ADMIN = "ADMIN"
    

class Ticket(Base):
    __tablename__ = 'tickets'
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    description = Column(Text, nullable=False)
    status = Column(SqlEnum(TicketStatus), default=TicketStatus.OPEN, nullable=False)
    user_email = Column(Text, nullable=False, index=True)
    user_full_name = Column(String(100), nullable=False)
    package_id = Column(String(100), nullable=False)
    
    image_url_1 = Column(String(500), nullable=False)
    image_url_2 = Column(String(500), nullable=True)
    image_url_3 = Column(String(500), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    comments = relationship('TicketComment', back_populates='ticket', cascade='all, delete')

    # user_phone = Column(String(20), nullable=False, index=True)
    # title = Column(String(255), nullable=True)

class TicketComment(Base):
    __tablename__ = 'ticket_comments'
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ticket_id = Column(UUID(as_uuid=True), ForeignKey("tickets.id", ondelete="CASCADE"), nullable=False)
    sender_type = Column(SqlEnum(SenderType), nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    ticket = relationship("Ticket", back_populates="comments")