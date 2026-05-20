from pydantic import BaseModel
from typing import Optional

class SalonBase(BaseModel):
    name: str
    address: Optional[str] = None
    district: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    services: Optional[str] = None
    price_range: Optional[str] = None
    rating: Optional[float] = None

class SalonCreate(SalonBase):
    pass

class SalonUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    district: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    services: Optional[str] = None
    price_range: Optional[str] = None
    rating: Optional[float] = None

class Salon(SalonBase):
    id: int

    class Config:
        from_attributes = True
