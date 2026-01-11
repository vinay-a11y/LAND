"""Agreement service with all calculations."""
from datetime import datetime
from typing import List, Optional
from uuid import uuid4
from backend.core.database import get_database
from backend.common.area_utils import area_to_guntas
from backend.common.date_utils import calculate_development_end_date, calculate_rent_months
from backend.common.financial_utils import (
    calculate_total_rent, calculate_agreement_value, 
    calculate_agreement_expenses, calculate_real_value_per_acre
)
from backend.common.validation_utils import validate_possession
from .models import AgreementCreate, AgreementUpdate, AgreementResponse

class AgreementService:
    def __init__(self):
        self.db = get_database()
        self.collection = self.db['agreements']
    
    def _calculate_derived_fields(self, agreement_data: dict) -> dict:
        """Calculate all derived fields for an agreement."""
        # Parse land area to guntas
        land_guntas = area_to_guntas(agreement_data['land_area'])
        
        # Calculate development end date
        development_end_date = calculate_development_end_date(
            agreement_data['agreement_date'],
            agreement_data['development_period_months']
        )
        
        # Calculate rent months
        possession_given = agreement_data['possession_status'] == 'Given'
        rent_months = calculate_rent_months(
            agreement_data['agreement_date'],
            development_end_date,
            possession_given,
            agreement_data.get('possession_date')
        )
        
        # Calculate total rent
        total_rent = calculate_total_rent(
            land_guntas,
            agreement_data['rent_per_sqft'],
            rent_months
        )
        
        # Calculate agreement value
        agreement_value = calculate_agreement_value(
            agreement_data['land_area'],
            agreement_data['free_builtup_area'],
            agreement_data['construction_cost_per_sqft']
        )
        
        # Calculate expenses
        expenses = calculate_agreement_expenses(agreement_value)
        
        # Calculate real value per acre
        real_value_per_acre = calculate_real_value_per_acre(
            expenses['total_expenses'],
            total_rent,
            agreement_data['land_area']
        )
        
        return {
            'land_area_guntas': land_guntas,
            'development_end_date': development_end_date,
            'rent_months': rent_months,
            'total_rent': total_rent,
            'agreement_value': agreement_value,
            'deposit': expenses['deposit'],
            'stamp_duty': expenses['stamp_duty'],
            'registration': expenses['registration'],
            'legal_charges': expenses['legal_charges'],
            'handling_charges': expenses['handling_charges'],
            'total_agreement_expenses': expenses['total_expenses'],
            'real_value_per_acre': real_value_per_acre
        }
    
    def create_agreement(self, agreement_data: AgreementCreate, user_id: str) -> AgreementResponse:
        """Create new agreement with all calculations."""
        # Validate possession
        if not validate_possession(agreement_data.possession_status, agreement_data.possession_date):
            raise ValueError('Invalid possession status and date combination')
        
        # Create base document
        agreement_doc = agreement_data.model_dump()
        agreement_doc['id'] = str(uuid4())
        agreement_doc['user_id'] = user_id
        agreement_doc['created_at'] = datetime.utcnow()
        agreement_doc['updated_at'] = datetime.utcnow()
        
        # Calculate derived fields
        derived = self._calculate_derived_fields(agreement_doc)
        agreement_doc.update(derived)
        
        # Insert to database
        self.collection.insert_one(agreement_doc)
        
        return AgreementResponse(**agreement_doc)
    
    def get_agreement(self, agreement_id: str) -> Optional[AgreementResponse]:
        """Get agreement by ID."""
        agreement = self.collection.find_one({'id': agreement_id})
        if not agreement:
            return None
        return AgreementResponse(**agreement)
    
    def list_agreements(self, user_id: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[AgreementResponse]:
        """List all agreements."""
        query = {'user_id': user_id} if user_id else {}
        agreements = list(self.collection.find(query).skip(skip).limit(limit))
        return [AgreementResponse(**a) for a in agreements]
    
    def update_agreement(self, agreement_id: str, update_data: AgreementUpdate) -> Optional[AgreementResponse]:
        """Update agreement and recalculate derived fields."""
        agreement = self.collection.find_one({'id': agreement_id})
        if not agreement:
            return None
        
        # Update with new data
        update_dict = {k: v for k, v in update_data.model_dump().items() if v is not None}
        agreement.update(update_dict)
        agreement['updated_at'] = datetime.utcnow()
        
        # Recalculate derived fields
        derived = self._calculate_derived_fields(agreement)
        agreement.update(derived)
        
        # Update in database
        self.collection.update_one({'id': agreement_id}, {'$set': agreement})
        
        return AgreementResponse(**agreement)
    
    def delete_agreement(self, agreement_id: str) -> bool:
        """Delete agreement."""
        result = self.collection.delete_one({'id': agreement_id})
        return result.deleted_count > 0
    
    def get_agreements_by_survey(self, survey_no: str) -> List[AgreementResponse]:
        """Get all agreements for a specific survey number."""
        agreements = list(self.collection.find({'survey_no': survey_no}))
        return [AgreementResponse(**a) for a in agreements]
