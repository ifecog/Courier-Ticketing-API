from uuid import UUID
from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class TicketStatus(str, Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class SenderType(str, Enum):
    USER = "USER"
    ADMIN = "ADMIN"


class TicketBase(BaseModel):
    title: str
    description: str
    user_phone: str
    user_full_name: str


class TicketCreate(TicketBase):
    pass


class TicketUpdate(BaseModel):
    status: TicketStatus


class TicketCommentBase(BaseModel):
    message: str
    sender_type: SenderType


class TicketCommentCreate(TicketCommentBase):
    pass


class TicketCommentOut(TicketCommentBase):
    id: UUID
    created_at: datetime

    class Config:
        orm_mode = True


class TicketOut(BaseModel):
    id: UUID
    title: str
    description: str
    user_phone: str
    user_full_name: str
    status: TicketStatus
    created_at: datetime
    updated_at: datetime
    comments: List[TicketCommentOut] = []

    class Config:
        orm_mode = True
