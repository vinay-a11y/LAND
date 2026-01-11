"""Dashboard service for analytics."""
from typing import Dict, List
from backend.core.database import get_database
from backend.common.area_utils import guntas_to_acres_string

class DashboardService:
    def __init__(self):
        self.db = get_database()
        self.agreements = self.db['agreements']
        self.projects = self.db['projects']
        self.buildings = self.db['buildings']
        self.galas = self.db['galas']
    
    def get_builder_dashboard(self, user_id: str) -> Dict:
        """Get comprehensive builder dashboard metrics."""
        # Get all agreements
        all_agreements = list(self.agreements.find({'user_id': user_id}))
        
        # Total land acquired
        total_land_guntas = sum(a.get('land_area_guntas', 0) for a in all_agreements)
        
        # Total commitments
        total_free_builtup = sum(a.get('free_builtup_area', 0) for a in all_agreements)
        total_free_carpet = sum(a.get('free_carpet_area', 0) for a in all_agreements)
        
        # Possession metrics
        possession_given = [a for a in all_agreements if a.get('possession_status') == 'Given']
        possession_pending = [a for a in all_agreements if a.get('possession_status') == 'Not Given']
        
        # Rent calculations
        total_rent_payable = sum(a.get('total_rent', 0) for a in possession_pending)
        total_rent_stopped = sum(a.get('total_rent', 0) for a in possession_given)
        
        # Builder saleable area
        all_galas = list(self.galas.find({'user_id': user_id}))
        builder_galas = [g for g in all_galas if g.get('owner_type') == 'Builder']
        owner_galas = [g for g in all_galas if g.get('owner_type') == 'Owner']
        
        builder_saleable_area = sum(g.get('area_sqft', 0) for g in builder_galas)
        owner_allocated_area = sum(g.get('area_sqft', 0) for g in owner_galas)
        
        # Revenue from sold galas
        sold_galas = [g for g in builder_galas if g.get('is_sold')]
        # Assuming average rate of 3000/sqft (can be made configurable)
        revenue_realized = sum(g.get('area_sqft', 0) * 3000 for g in sold_galas)
        
        # Projects summary
        all_projects = list(self.projects.find({'user_id': user_id}))
        projects_by_status = {}
        for project in all_projects:
            status = project.get('status', 'Draft')
            projects_by_status[status] = projects_by_status.get(status, 0) + 1
        
        return {
            'total_agreements': len(all_agreements),
            'total_land_acquired': {
                'guntas': total_land_guntas,
                'display': guntas_to_acres_string(total_land_guntas)
            },
            'commitments': {
                'total_free_builtup_sqft': total_free_builtup,
                'total_free_carpet_sqft': total_free_carpet
            },
            'possession': {
                'given_count': len(possession_given),
                'pending_count': len(possession_pending),
                'given_percentage': round((len(possession_given) / len(all_agreements) * 100) if all_agreements else 0, 2)
            },
            'rent': {
                'total_payable': total_rent_payable,
                'total_stopped': total_rent_stopped,
                'active_rent_agreements': len(possession_pending)
            },
            'inventory': {
                'total_galas': len(all_galas),
                'builder_galas': len(builder_galas),
                'owner_galas': len(owner_galas),
                'builder_saleable_area_sqft': builder_saleable_area,
                'owner_allocated_area_sqft': owner_allocated_area
            },
            'revenue': {
                'realized_from_sales': revenue_realized,
                'sold_units': len(sold_galas)
            },
            'projects': {
                'total': len(all_projects),
                'by_status': projects_by_status
            }
        }
    
    def get_owner_dashboard(self, agreement_id: str) -> Dict:
        """Get owner-specific dashboard for an agreement."""
        agreement = self.agreements.find_one({'id': agreement_id})
        if not agreement:
            raise ValueError('Agreement not found')
        
        # Get allocated galas
        owner_galas = list(self.galas.find({'owner_id': agreement_id}))
        total_allocated = sum(g.get('area_sqft', 0) for g in owner_galas)
        
        remaining = agreement.get('free_builtup_area', 0) - total_allocated
        
        return {
            'agreement_id': agreement_id,
            'owner_name': agreement.get('land_owner'),
            'land_contributed': {
                'area': agreement.get('land_area'),
                'guntas': agreement.get('land_area_guntas'),
                'survey_no': agreement.get('survey_no')
            },
            'entitlements': {
                'free_builtup_area_sqft': agreement.get('free_builtup_area'),
                'free_carpet_area_sqft': agreement.get('free_carpet_area')
            },
            'allocation_status': {
                'allocated_sqft': total_allocated,
                'remaining_sqft': max(0, remaining),
                'allocation_percentage': round((total_allocated / agreement.get('free_builtup_area', 1) * 100), 2),
                'is_complete': remaining <= 0
            },
            'possession': {
                'status': agreement.get('possession_status'),
                'date': agreement.get('possession_date')
            },
            'galas': [
                {
                    'id': g['id'],
                    'unit_number': g.get('unit_number'),
                    'area_sqft': g.get('area_sqft'),
                    'floor_number': g.get('floor_number'),
                    'unit_type': g.get('unit_type')
                }
                for g in owner_galas
            ]
        }
    
    def get_agreement_summary(self, user_id: str) -> List[Dict]:
        """Get summary of all agreements with key metrics."""
        agreements = list(self.agreements.find({'user_id': user_id}))
        
        summary = []
        for agreement in agreements:
            # Get allocated galas
            owner_galas = list(self.galas.find({'owner_id': agreement['id']}))
            total_allocated = sum(g.get('area_sqft', 0) for g in owner_galas)
            
            summary.append({
                'id': agreement['id'],
                'survey_no': agreement.get('survey_no'),
                'owner_name': agreement.get('land_owner'),
                'land_area': agreement.get('land_area'),
                'possession_status': agreement.get('possession_status'),
                'rent_payable': agreement.get('total_rent', 0),
                'free_builtup_committed': agreement.get('free_builtup_area'),
                'allocated': total_allocated,
                'allocation_complete': total_allocated >= agreement.get('free_builtup_area', 0)
            })
        
        return summary
