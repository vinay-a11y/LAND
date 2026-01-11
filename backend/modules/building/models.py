"""Building models and schemas."""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BuildingCreate(BaseModel):
    project_id: str
    name: str
    survey_no: str  # Which survey this building is on
    total_area_sqft: float
    floors: int
    description: Optional[str] = None

class BuildingUpdate(BaseModel):
    name: Optional[str] = None
    total_area_sqft: Optional[float] = None
    floors: Optional[int] = None
    description: Optional[str] = None

class BuildingResponse(BaseModel):
    id: str
    project_id: str
    name: str
    survey_no: str
    total_area_sqft: float
    floors: int
    description: Optional[str]
    allocated_area_sqft: float  # Sum of galas
    remaining_area_sqft: float
    created_at: datetime
    updated_at: datetime
