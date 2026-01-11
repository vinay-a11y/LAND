"""Ownership allocation endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List, Dict
from pydantic import BaseModel
from backend.api.deps import get_current_user
from backend.modules.auth.models import UserResponse
from backend.modules.ownership.service import OwnershipService

router = APIRouter()

def get_service():
    from backend.modules.
ownership_service = OwnershipService()

class AllocateGalasRequest(BaseModel):
    agreement_id: str
    gala_ids: List[str]

@router.post("/allocate", response_model=Dict)
async def allocate_galas(request: AllocateGalasRequest, user: UserResponse = Depends(get_current_user)):
    """
    Allocate multiple galas to an owner based on agreement.
    """
    try:
        return ownership_service.allocate_galas_to_owner(request.agreement_id, request.gala_ids)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/status/{agreement_id}", response_model=Dict)
async def check_allocation_status(agreement_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Check allocation status for an agreement.
    """
    try:
        return ownership_service.check_allocation_status(agreement_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("/builder-galas/{project_id}", response_model=List)
async def get_builder_galas(project_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get all galas available to builder.
    """
    return ownership_service.get_builder_available_galas(project_id)
