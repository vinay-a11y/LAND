"""Gala (unit) models and schemas."""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class GalaCreate(BaseModel):
    building_id: str
    unit_number: str
    floor_number: int
    area_sqft: float
    unit_type: str  # e.g., '1BHK', '2BHK', 'Shop', etc.
    description: Optional[str] = None

class GalaUpdate(BaseModel):
    unit_number: Optional[str] = None
    floor_number: Optional[int] = None
    area_sqft: Optional[float] = None
    unit_type: Optional[str] = None
    description: Optional[str] = None

class GalaResponse(BaseModel):
    id: str
    building_id: str
    unit_number: str
    floor_number: int
    area_sqft: float
    unit_type: str
    description: Optional[str]
    owner_type: str  # 'Builder' or 'Owner'
    owner_id: Optional[str]  # Agreement ID if owner, null if builder
    owner_name: Optional[str]
    is_sold: bool
    created_at: datetime
    updated_at: datetime
