"""Building service."""
from datetime import datetime
from typing import List, Optional
from uuid import uuid4
from backend.core.database import get_database
from backend.common.validation_utils import validate_building_land_allocation
from backend.common.area_utils import area_to_guntas, guntas_from_sqft
from .models import BuildingCreate, BuildingUpdate, BuildingResponse

class BuildingService:
    def __init__(self):
        self.db = get_database()
        self.collection = self.db['buildings']
        self.galas_collection = self.db['galas']
        self.agreements_collection = self.db['agreements']
    
    def _calculate_allocated_area(self, building_id: str) -> float:
        """Calculate total allocated area from galas."""
        galas = list(self.galas_collection.find({'building_id': building_id}))
        return sum(g.get('area_sqft', 0) for g in galas)
    
    def _validate_land_availability(self, survey_no: str, building_area_sqft: float) -> bool:
        """Validate that enough land is available in the survey."""
        # Get all agreements for this survey
        agreements = list(self.agreements_collection.find({'survey_no': survey_no}))
        if not agreements:
            raise ValueError(f'No agreements found for survey {survey_no}')
        
        total_land_guntas = sum(a.get('land_area_guntas', 0) for a in agreements)
        
        # Get existing buildings on this survey
        existing_buildings = list(self.collection.find({'survey_no': survey_no}))
        used_land_sqft = sum(b.get('total_area_sqft', 0) for b in existing_buildings)
        
        # Convert guntas to sqft (1 gunta = 1089 sqft)
        available_land_sqft = total_land_guntas * 1089.0
        
        return validate_building_land_allocation(
            building_area_sqft + used_land_sqft,
            available_land_sqft
        )
    
    def create_building(self, building_data: BuildingCreate, user_id: str) -> BuildingResponse:
        """Create new building with land validation."""
        # Validate land availability
        if not self._validate_land_availability(building_data.survey_no, building_data.total_area_sqft):
            raise ValueError('Insufficient land available in survey for this building')
        
        building_doc = building_data.model_dump()
        building_doc['id'] = str(uuid4())
        building_doc['user_id'] = user_id
        building_doc['allocated_area_sqft'] = 0.0
        building_doc['remaining_area_sqft'] = building_data.total_area_sqft
        building_doc['created_at'] = datetime.utcnow()
        building_doc['updated_at'] = datetime.utcnow()
        
        self.collection.insert_one(building_doc)
        return BuildingResponse(**building_doc)
    
    def get_building(self, building_id: str) -> Optional[BuildingResponse]:
        """Get building by ID."""
        building = self.collection.find_one({'id': building_id})
        if not building:
            return None
        
        # Update allocated area
        building['allocated_area_sqft'] = self._calculate_allocated_area(building_id)
        building['remaining_area_sqft'] = building['total_area_sqft'] - building['allocated_area_sqft']
        
        return BuildingResponse(**building)
    
    def list_buildings(self, project_id: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[BuildingResponse]:
        """List all buildings."""
        query = {'project_id': project_id} if project_id else {}
        buildings = list(self.collection.find(query).skip(skip).limit(limit))
        
        for building in buildings:
            building['allocated_area_sqft'] = self._calculate_allocated_area(building['id'])
            building['remaining_area_sqft'] = building['total_area_sqft'] - building['allocated_area_sqft']
        
        return [BuildingResponse(**b) for b in buildings]
    
    def update_building(self, building_id: str, update_data: BuildingUpdate) -> Optional[BuildingResponse]:
        """Update building."""
        building = self.collection.find_one({'id': building_id})
        if not building:
            return None
        
        update_dict = {k: v for k, v in update_data.model_dump().items() if v is not None}
        building.update(update_dict)
        building['updated_at'] = datetime.utcnow()
        
        # Update remaining area
        building['allocated_area_sqft'] = self._calculate_allocated_area(building_id)
        building['remaining_area_sqft'] = building['total_area_sqft'] - building['allocated_area_sqft']
        
        self.collection.update_one({'id': building_id}, {'$set': building})
        return BuildingResponse(**building)
    
    def delete_building(self, building_id: str) -> bool:
        """Delete building."""
        # Check if building has galas
        galas_count = self.galas_collection.count_documents({'building_id': building_id})
        if galas_count > 0:
            raise ValueError('Cannot delete building with existing galas')
        
        result = self.collection.delete_one({'id': building_id})
        return result.deleted_count > 0
