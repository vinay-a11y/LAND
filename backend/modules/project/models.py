"""Project models and schemas."""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    location: str
    agreement_ids: List[str] = Field(default_factory=list)
    status: str = Field(default='Draft')  # Draft, Land Locked, Construction, Possession, Completed

class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    agreement_ids: Optional[List[str]] = None
    status: Optional[str] = None

class ProjectResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    location: str
    agreement_ids: List[str]
    status: str
    
    # Derived/Calculated fields
    total_land_guntas: float
    total_land_display: str
    total_free_builtup: float
    total_free_carpet: float
    total_agreements: int
    
    created_at: datetime
    updated_at: datetime
