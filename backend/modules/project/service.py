"""Project service."""
from datetime import datetime
from typing import List, Optional
from uuid import uuid4
from backend.core.database import get_database
from backend.common.area_utils import guntas_to_acres_string
from .models import ProjectCreate, ProjectUpdate, ProjectResponse

class ProjectService:
    def __init__(self):
        self.db = get_database()
        self.collection = self.db['projects']
        self.agreements_collection = self.db['agreements']
    
    def _calculate_project_totals(self, agreement_ids: List[str]) -> dict:
        """Calculate totals from linked agreements."""
        if not agreement_ids:
            return {
                'total_land_guntas': 0.0,
                'total_land_display': '0 guntas',
                'total_free_builtup': 0.0,
                'total_free_carpet': 0.0,
                'total_agreements': 0
            }
        
        agreements = list(self.agreements_collection.find({'id': {'$in': agreement_ids}}))
        
        total_land_guntas = sum(a.get('land_area_guntas', 0) for a in agreements)
        total_free_builtup = sum(a.get('free_builtup_area', 0) for a in agreements)
        total_free_carpet = sum(a.get('free_carpet_area', 0) for a in agreements)
        
        return {
            'total_land_guntas': total_land_guntas,
            'total_land_display': guntas_to_acres_string(total_land_guntas),
            'total_free_builtup': total_free_builtup,
            'total_free_carpet': total_free_carpet,
            'total_agreements': len(agreements)
        }
    
    def create_project(self, project_data: ProjectCreate, user_id: str) -> ProjectResponse:
        """Create new project."""
        project_doc = project_data.model_dump()
        project_doc['id'] = str(uuid4())
        project_doc['user_id'] = user_id
        project_doc['created_at'] = datetime.utcnow()
        project_doc['updated_at'] = datetime.utcnow()
        
        # Calculate totals
        totals = self._calculate_project_totals(project_doc['agreement_ids'])
        project_doc.update(totals)
        
        self.collection.insert_one(project_doc)
        return ProjectResponse(**project_doc)
    
    def get_project(self, project_id: str) -> Optional[ProjectResponse]:
        """Get project by ID."""
        project = self.collection.find_one({'id': project_id})
        if not project:
            return None
        return ProjectResponse(**project)
    
    def list_projects(self, user_id: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[ProjectResponse]:
        """List all projects."""
        query = {'user_id': user_id} if user_id else {}
        projects = list(self.collection.find(query).skip(skip).limit(limit))
        return [ProjectResponse(**p) for p in projects]
    
    def update_project(self, project_id: str, update_data: ProjectUpdate) -> Optional[ProjectResponse]:
        """Update project."""
        project = self.collection.find_one({'id': project_id})
        if not project:
            return None
        
        update_dict = {k: v for k, v in update_data.model_dump().items() if v is not None}
        project.update(update_dict)
        project['updated_at'] = datetime.utcnow()
        
        # Recalculate totals
        totals = self._calculate_project_totals(project['agreement_ids'])
        project.update(totals)
        
        self.collection.update_one({'id': project_id}, {'$set': project})
        return ProjectResponse(**project)
    
    def delete_project(self, project_id: str) -> bool:
        """Delete project."""
        result = self.collection.delete_one({'id': project_id})
        return result.deleted_count > 0
    
    def add_agreement_to_project(self, project_id: str, agreement_id: str) -> Optional[ProjectResponse]:
        """Add agreement to project."""
        project = self.collection.find_one({'id': project_id})
        if not project:
            return None
        
        if agreement_id not in project['agreement_ids']:
            project['agreement_ids'].append(agreement_id)
            project['updated_at'] = datetime.utcnow()
            
            # Recalculate totals
            totals = self._calculate_project_totals(project['agreement_ids'])
            project.update(totals)
            
            self.collection.update_one({'id': project_id}, {'$set': project})
        
        return ProjectResponse(**project)
