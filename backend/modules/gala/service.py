"""Gala (unit) service."""
from datetime import datetime
from typing import List, Optional
from uuid import uuid4
from backend.core.database import get_database
from backend.common.validation_utils import validate_gala_total_area
from .models import GalaCreate, GalaUpdate, GalaResponse

class GalaService:
    def __init__(self):
        self.db = get_database()
        self.collection = self.db['galas']
        self.buildings_collection = self.db['buildings']
    
    def _validate_building_capacity(self, building_id: str, new_area: float) -> bool:
        """Validate that building has capacity for new gala."""
        building = self.buildings_collection.find_one({'id': building_id})
        if not building:
            raise ValueError('Building not found')
        
        existing_galas = list(self.collection.find({'building_id': building_id}))
        total_existing_area = sum(g.get('area_sqft', 0) for g in existing_galas)
        
        return (total_existing_area + new_area) <= building['total_area_sqft']
    
    def create_gala(self, gala_data: GalaCreate, user_id: str) -> GalaResponse:
        """Create new gala/unit."""
        # Validate building capacity
        if not self._validate_building_capacity(gala_data.building_id, gala_data.area_sqft):
            raise ValueError('Building does not have enough remaining area for this unit')
        
        gala_doc = gala_data.model_dump()
        gala_doc['id'] = str(uuid4())
        gala_doc['user_id'] = user_id
        gala_doc['owner_type'] = 'Builder'  # Default to builder
        gala_doc['owner_id'] = None
        gala_doc['owner_name'] = None
        gala_doc['is_sold'] = False
        gala_doc['created_at'] = datetime.utcnow()
        gala_doc['updated_at'] = datetime.utcnow()
        
        self.collection.insert_one(gala_doc)
        return GalaResponse(**gala_doc)
    
    def get_gala(self, gala_id: str) -> Optional[GalaResponse]:
        """Get gala by ID."""
        gala = self.collection.find_one({'id': gala_id})
        if not gala:
            return None
        return GalaResponse(**gala)
    
    def list_galas(self, building_id: Optional[str] = None, owner_type: Optional[str] = None, 
                   skip: int = 0, limit: int = 100) -> List[GalaResponse]:
        """List all galas with optional filters."""
        query = {}
        if building_id:
            query['building_id'] = building_id
        if owner_type:
            query['owner_type'] = owner_type
        
        galas = list(self.collection.find(query).skip(skip).limit(limit))
        return [GalaResponse(**g) for g in galas]
    
    def update_gala(self, gala_id: str, update_data: GalaUpdate) -> Optional[GalaResponse]:
        """Update gala."""
        gala = self.collection.find_one({'id': gala_id})
        if not gala:
            return None
        
        update_dict = {k: v for k, v in update_data.model_dump().items() if v is not None}
        gala.update(update_dict)
        gala['updated_at'] = datetime.utcnow()
        
        self.collection.update_one({'id': gala_id}, {'$set': gala})
        return GalaResponse(**gala)
    
    def delete_gala(self, gala_id: str) -> bool:
        """Delete gala."""
        result = self.collection.delete_one({'id': gala_id})
        return result.deleted_count > 0
    
    def assign_gala_to_owner(self, gala_id: str, agreement_id: str, owner_name: str) -> Optional[GalaResponse]:
        """Assign gala to an owner (from agreement)."""
        gala = self.collection.find_one({'id': gala_id})
        if not gala:
            return None
        
        if gala['owner_type'] != 'Builder':
            raise ValueError('Gala already assigned to an owner')
        
        gala['owner_type'] = 'Owner'
        gala['owner_id'] = agreement_id
        gala['owner_name'] = owner_name
        gala['updated_at'] = datetime.utcnow()
        
        self.collection.update_one({'id': gala_id}, {'$set': gala})
        return GalaResponse(**gala)
    
    def get_galas_by_owner(self, agreement_id: str) -> List[GalaResponse]:
        """Get all galas assigned to an owner."""
        galas = list(self.collection.find({'owner_id': agreement_id}))
        return [GalaResponse(**g) for g in galas]
