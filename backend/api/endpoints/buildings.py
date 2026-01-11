"""Building endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List, Optional
from backend.api.deps import get_current_user
from backend.modules.auth.models import UserResponse
from backend.modules.building.models import BuildingCreate, BuildingUpdate, BuildingResponse
from backend.modules.building.service import BuildingService

router = APIRouter()

def get_service():
    from backend.modules.
building_service = BuildingService()

@router.post("/", response_model=BuildingResponse, status_code=status.HTTP_201_CREATED)
async def create_building(building_data: BuildingCreate, user: UserResponse = Depends(get_current_user)):
    """
    Create a new building with land validation.
    """
    try:
        return building_service.create_building(building_data, user.id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[BuildingResponse])
async def list_buildings(project_id: Optional[str] = None, skip: int = 0, limit: int = 100, user: UserResponse = Depends(get_current_user)):
    """
    List all buildings, optionally filtered by project.
    """
    return building_service.list_buildings(project_id, skip, limit)

@router.get("/{building_id}", response_model=BuildingResponse)
async def get_building(building_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get specific building by ID.
    """
    building = building_service.get_building(building_id)
    if not building:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Building not found")
    return building

@router.put("/{building_id}", response_model=BuildingResponse)
async def update_building(building_id: str, update_data: BuildingUpdate, user: UserResponse = Depends(get_current_user)):
    """
    Update building.
    """
    building = building_service.update_building(building_id, update_data)
    if not building:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Building not found")
    return building

@router.delete("/{building_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_building(building_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Delete building (only if no galas exist).
    """
    try:
        success = building_service.delete_building(building_id)
        if not success:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Building not found")
        return None
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
