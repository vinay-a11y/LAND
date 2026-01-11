"""Validation utilities for business rules."""
from typing import List, Dict

def validate_possession(possession_status: str, possession_date) -> bool:
    """
    Validate possession status and date.
    
    Rules:
    - If possession status is 'Given', possession_date must be provided
    - If possession status is 'Not Given', possession_date should be None
    """
    if possession_status == 'Given':
        return possession_date is not None
    elif possession_status == 'Not Given':
        return possession_date is None
    return False

def validate_building_land_allocation(building_area: float, available_survey_land: float) -> bool:
    """
    Validate that building area doesn't exceed available land.
    """
    return building_area <= available_survey_land

def validate_gala_total_area(galas: List[Dict], building_area: float, tolerance: float = 0.01) -> bool:
    """
    Validate that sum of gala areas matches building area (with small tolerance).
    """
    total_gala_area = sum(g.get('area', 0) for g in galas)
    difference = abs(total_gala_area - building_area)
    return difference <= tolerance

def validate_owner_allocation(owner_galas: List[Dict], required_free_builtup: float, 
                              tolerance: float = 0.01) -> bool:
    """
    Validate that owner galas match the free built-up area commitment.
    """
    total_owner_area = sum(g.get('area', 0) for g in owner_galas)
    difference = abs(total_owner_area - required_free_builtup)
    return difference <= tolerance

def can_proceed_to_possession(owner_allocated: float, required_free_builtup: float) -> bool:
    """
    Check if possession can be given (all owner entitlements must be allocated).
    """
    return owner_allocated >= required_free_builtup
