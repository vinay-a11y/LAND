"""Gala (unit) endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List, Optional
from backend.api.deps import get_current_user
from backend.modules.auth.models import UserResponse
from backend.modules.gala.models import GalaCreate, GalaUpdate, GalaResponse
from backend.modules.gala.service import GalaService

router = APIRouter()

def get_service():
    from backend.modules.
gala_service = GalaService()

@router.post("/", response_model=GalaResponse, status_code=status.HTTP_201_CREATED)
async def create_gala(gala_data: GalaCreate, user: UserResponse = Depends(get_current_user)):
    """
    Create a new gala/unit.
    """
    try:
        return gala_service.create_gala(gala_data, user.id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[GalaResponse])
async def list_galas(building_id: Optional[str] = None, owner_type: Optional[str] = None, skip: int = 0, limit: int = 100, user: UserResponse = Depends(get_current_user)):
    """
    List all galas with optional filters.
    """
    return gala_service.list_galas(building_id, owner_type, skip, limit)

@router.get("/{gala_id}", response_model=GalaResponse)
async def get_gala(gala_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get specific gala by ID.
    """
    gala = gala_service.get_gala(gala_id)
    if not gala:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Gala not found")
    return gala

@router.put("/{gala_id}", response_model=GalaResponse)
async def update_gala(gala_id: str, update_data: GalaUpdate, user: UserResponse = Depends(get_current_user)):
    """
    Update gala.
    """
    gala = gala_service.update_gala(gala_id, update_data)
    if not gala:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Gala not found")
    return gala

@router.delete("/{gala_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_gala(gala_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Delete gala.
    """
    success = gala_service.delete_gala(gala_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Gala not found")
    return None

@router.get("/by-owner/{agreement_id}", response_model=List[GalaResponse])
async def get_galas_by_owner(agreement_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get all galas assigned to an owner.
    """
    return gala_service.get_galas_by_owner(agreement_id)
