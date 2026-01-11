"""Dashboard endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import Dict, List
from backend.api.deps import get_current_user
from backend.modules.auth.models import UserResponse
from backend.modules.dashboard.service import DashboardService

router = APIRouter()

def get_service():
    from backend.modules.
dashboard_service = DashboardService()

@router.get("/builder", response_model=Dict)
async def get_builder_dashboard(user: UserResponse = Depends(get_current_user)):
    """
    Get comprehensive builder dashboard with all metrics.
    """
    return dashboard_service.get_builder_dashboard(user.id)

@router.get("/owner/{agreement_id}", response_model=Dict)
async def get_owner_dashboard(agreement_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get owner-specific dashboard for an agreement.
    """
    try:
        return dashboard_service.get_owner_dashboard(agreement_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("/agreements-summary", response_model=List[Dict])
async def get_agreements_summary(user: UserResponse = Depends(get_current_user)):
    """
    Get summary of all agreements with key metrics.
    """
    return dashboard_service.get_agreement_summary(user.id)
