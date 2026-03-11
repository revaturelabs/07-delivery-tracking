from pydantic import BaseModel, Field
from typing import Optional


class DeliveryCreateSchema(BaseModel):
    sender_name: str = Field(..., min_length=1, max_length=200)
    sender_address: str = Field(..., min_length=1, max_length=500)
    receiver_name: str = Field(..., min_length=1, max_length=200)
    receiver_address: str = Field(..., min_length=1, max_length=500)
    receiver_phone: str = Field(..., min_length=1, max_length=20)
    package_description: str = Field(..., min_length=1, max_length=2000)
    assigned_driver: Optional[str] = None
    estimated_delivery_date: Optional[str] = None


class DeliveryUpdateSchema(BaseModel):
    sender_name: Optional[str] = Field(None, min_length=1, max_length=200)
    sender_address: Optional[str] = Field(None, min_length=1, max_length=500)
    receiver_name: Optional[str] = Field(None, min_length=1, max_length=200)
    receiver_address: Optional[str] = Field(None, min_length=1, max_length=500)
    receiver_phone: Optional[str] = Field(None, min_length=1, max_length=20)
    package_description: Optional[str] = Field(None, min_length=1, max_length=2000)
    assigned_driver: Optional[str] = None
    estimated_delivery_date: Optional[str] = None
    status: Optional[str] = Field(
        None,
        pattern="^(pending|picked_up|in_transit|out_for_delivery|delivered|failed|cancelled)$",
    )
    version: int


class DeliveryListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    assigned_driver: Optional[str] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    search: Optional[str] = None
