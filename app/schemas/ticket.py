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
    description: str
    user_email: str
    package_id: str
    user_full_name: str
    image_url_1: Optional[str] = None
    image_url_2: Optional[str] = None
    image_url_3: Optional[str] = None


class TicketCreate(TicketBase):
    pass


class TicketCommentBase(BaseModel):
    message: str
    sender_type: SenderType = SenderType.USER


class TicketCommentCreate(TicketCommentBase):
    pass


class TicketCommentOut(TicketCommentBase):
    id: UUID
    created_at: datetime

    class Config:
        orm_mode = True


class TicketOut(BaseModel):
    id: UUID
    description: str
    user_email: str
    package_id: str
    user_full_name: str
    status: TicketStatus
    image_url_1: Optional[str]
    image_url_2: Optional[str]
    image_url_3: Optional[str]
    created_at: datetime
    updated_at: datetime
    comments: List[TicketCommentOut] = []

    class Config:
        orm_mode = True

