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

# # fast+-qXL4pPERUQox-Ca1GYqpcEDN5G7ScpSZ6knNUsiETEbVm1rGFRvaFYFBz6ee9zVXAI8

# {
#   "name": "Digital Mouse",
#   "description": "A digital mouse, can be argued, to be more efficient than an analog mouse",
#   "images": [
#      "https://cdn.example.com/images/damage1.jpg",
#      "https://cdn.example.com/images/damage2.jpg"
#   ],
#   "sender_name": "John Doe",
#   "sender_phone": "09018987756",
#   "receiver_name": "Jane Doe",
#   "receiver_phone": "09087768857",
#   "pickup_address": "Challenge, Ibadan",
#   "delivery_address": "Yaba, Lagos",
#   "distance_km": 1000,
#   "insured": false
# }

# {
#   "method": "distance",
#   "base_price": "1000.00",
#   "price_per_km": "200.00",
#   "price_per_kg": "1000.00",
#   "price_small": "300.00",
#   "price_medium": "500.00",
#   "price_large": "1000.00",
#   "is_insurance_enabled": false,
#   "insurance_percentage": "0.00",
#   "uuid": "3eebb0c1-2353-4f46-8966-845ec4e62247",
#   "tenant_id": "0961eba9-7945-4804-88ac-e001f998c25d",
#   "is_active": false,
#   "created_at": "2025-11-10T14:35:18.115538",
#   "updated_at": "2025-11-10T14:35:18.115546"
# }