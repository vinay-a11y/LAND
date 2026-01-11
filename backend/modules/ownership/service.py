"""Ownership allocation service."""
from typing import List, Dict
from backend.core.database import get_database
from backend.common.validation_utils import validate_owner_allocation, can_proceed_to_possession
from backend.modules.gala.service import GalaService
from backend.modules.agreement.service import AgreementService

class OwnershipService:
    def __init__(self):
        self.db = get_database()
        self.gala_service = GalaService()
        self.agreement_service = AgreementService()
    
    def allocate_galas_to_owner(self, agreement_id: str, gala_ids: List[str]) -> Dict:
        """Allocate multiple galas to an owner based on agreement."""
        # Get agreement
        agreement = self.agreement_service.get_agreement(agreement_id)
        if not agreement:
            raise ValueError('Agreement not found')
        
        # Get galas
        galas = [self.gala_service.get_gala(gid) for gid in gala_ids]
        if None in galas:
            raise ValueError('One or more galas not found')
        
        # Calculate total area
        total_area = sum(g.area_sqft for g in galas)
        
        # Validate allocation matches free built-up area
        if not validate_owner_allocation(
            [{'area': g.area_sqft} for g in galas],
            agreement.free_builtup_area
        ):
            raise ValueError(
                f'Total gala area ({total_area} sqft) does not match '
                f'free built-up area ({agreement.free_builtup_area} sqft)'
            )
        
        # Assign galas to owner
        assigned_galas = []
        for gala_id in gala_ids:
            assigned_gala = self.gala_service.assign_gala_to_owner(
                gala_id, agreement_id, agreement.land_owner
            )
            assigned_galas.append(assigned_gala)
        
        return {
            'success': True,
            'agreement_id': agreement_id,
            'owner_name': agreement.land_owner,
            'allocated_galas': len(assigned_galas),
            'total_area_allocated': total_area,
            'required_area': agreement.free_builtup_area,
            'galas': assigned_galas
        }
    
    def check_allocation_status(self, agreement_id: str) -> Dict:
        """Check allocation status for an agreement."""
        agreement = self.agreement_service.get_agreement(agreement_id)
        if not agreement:
            raise ValueError('Agreement not found')
        
        # Get allocated galas
        allocated_galas = self.gala_service.get_galas_by_owner(agreement_id)
        total_allocated = sum(g.area_sqft for g in allocated_galas)
        
        remaining = agreement.free_builtup_area - total_allocated
        can_give_possession = can_proceed_to_possession(total_allocated, agreement.free_builtup_area)
        
        return {
            'agreement_id': agreement_id,
            'owner_name': agreement.land_owner,
            'required_builtup_area': agreement.free_builtup_area,
            'allocated_area': total_allocated,
            'remaining_area': max(0, remaining),
            'allocation_complete': can_give_possession,
            'can_give_possession': can_give_possession,
            'allocated_galas_count': len(allocated_galas),
            'galas': allocated_galas
        }
    
    def get_builder_available_galas(self, project_id: str) -> List:
        """Get all galas available to builder (not assigned to owners)."""
        return self.gala_service.list_galas(owner_type='Builder', limit=1000)
