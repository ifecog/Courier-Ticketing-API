from enum import Enum
from pydantic import BaseModel


class TicketStatus(str, Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class SenderType(str, Enum):
    USER = "USER"
    ADMIN = "ADMIN"

class TicketUpdate(BaseModel):
    status: TicketStatus


class AdminCommentBase(BaseModel):
    message: str
    sender_type: SenderType = SenderType.ADMIN


class AdminCommentCreate(AdminCommentBase):
    pass


