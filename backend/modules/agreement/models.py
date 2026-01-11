"""Agreement models and schemas."""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class AgreementCreate(BaseModel):
    survey_no: str
    land_owner: str
    firm_name: Optional[str] = None
    land_area: str  # String like "5 acres 20 guntas"
    development_period_months: int
    possession_status: str = Field(default='Not Given')  # 'Given' or 'Not Given'
    possession_date: Optional[datetime] = None
    rent_per_sqft: float = 0.0
    free_builtup_area: float  # Free BU in sqft
    free_carpet_area: float  # Free CP in sqft
    construction_cost_per_sqft: float = Field(default=2000.0)
    agreement_date: datetime = Field(default_factory=datetime.utcnow)

class AgreementUpdate(BaseModel):
    survey_no: Optional[str] = None
    land_owner: Optional[str] = None
    firm_name: Optional[str] = None
    land_area: Optional[str] = None
    development_period_months: Optional[int] = None
    possession_status: Optional[str] = None
    possession_date: Optional[datetime] = None
    rent_per_sqft: Optional[float] = None
    free_builtup_area: Optional[float] = None
    free_carpet_area: Optional[float] = None
    construction_cost_per_sqft: Optional[float] = None

class AgreementResponse(BaseModel):
    id: str
    survey_no: str
    land_owner: str
    firm_name: Optional[str]
    land_area: str
    land_area_guntas: float
    development_period_months: int
    possession_status: str
    possession_date: Optional[datetime]
    rent_per_sqft: float
    free_builtup_area: float
    free_carpet_area: float
    construction_cost_per_sqft: float
    agreement_date: datetime
    
    # Derived/Calculated fields
    development_end_date: datetime
    rent_months: int
    total_rent: float
    agreement_value: float
    deposit: float
    stamp_duty: float
    registration: float
    legal_charges: float
    handling_charges: float
    total_agreement_expenses: float
    real_value_per_acre: float
    
    created_at: datetime
    updated_at: datetime
