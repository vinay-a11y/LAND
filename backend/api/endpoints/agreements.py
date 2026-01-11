"""Agreement endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from backend.api.deps import get_current_user
from backend.modules.auth.models import UserResponse
from backend.modules.agreement.models import AgreementCreate, AgreementUpdate, AgreementResponse
from backend.modules.agreement.service import AgreementService

router = APIRouter()

def get_service():
    from backend.modules.
agreement_service = AgreementService()

@router.post("/", response_model=AgreementResponse, status_code=status.HTTP_201_CREATED)
async def create_agreement(agreement_data: AgreementCreate, user: UserResponse = Depends(get_current_user)):
    """
    Create a new agreement with all calculations.
    """
    try:
        return agreement_service.create_agreement(agreement_data, user.id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[AgreementResponse])
async def list_agreements(skip: int = 0, limit: int = 100, user: UserResponse = Depends(get_current_user)):
    """
    List all agreements for the current user.
    """
    return agreement_service.list_agreements(user.id, skip, limit)

@router.get("/{agreement_id}", response_model=AgreementResponse)
async def get_agreement(agreement_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get specific agreement by ID.
    """
    agreement = agreement_service.get_agreement(agreement_id)
    if not agreement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agreement not found")
    return agreement

@router.put("/{agreement_id}", response_model=AgreementResponse)
async def update_agreement(agreement_id: str, update_data: AgreementUpdate, user: UserResponse = Depends(get_current_user)):
    """
    Update agreement and recalculate derived fields.
    """
    agreement = agreement_service.update_agreement(agreement_id, update_data)
    if not agreement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agreement not found")
    return agreement

@router.delete("/{agreement_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_agreement(agreement_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Delete agreement.
    """
    success = agreement_service.delete_agreement(agreement_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agreement not found")
    return None

@router.get("/by-survey/{survey_no}", response_model=List[AgreementResponse])
async def get_agreements_by_survey(survey_no: str, user: UserResponse = Depends(get_current_user)):
    """
    Get all agreements for a specific survey number.
    """
    return agreement_service.get_agreements_by_survey(survey_no)
