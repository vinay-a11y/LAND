"""Financial calculation utilities for agreements."""
from typing import Dict
from .area_utils import area_to_guntas, GUNTAS_PER_ACRE

# Standard rates (can be configured)
STAMP_DUTY_RATE = 0.05  # 5% of agreement value
REGISTRATION_RATE = 0.01  # 1% of agreement value
LEGAL_CHARGES_RATE = 0.005  # 0.5% of agreement value
HANDLING_CHARGES_RATE = 0.005  # 0.5% of agreement value
DEPOSIT_RATE = 0.10  # 10% of agreement value

def calculate_total_rent(land_area_guntas: float, rent_per_sqft: float, rent_months: int) -> float:
    """
    Calculate total rent based on land area, rate per sqft, and months.
    
    Formula: land_area_guntas * 1089 (sqft per gunta) * rent_per_sqft * rent_months
    """
    if rent_months == 0:
        return 0.0
    
    total_sqft = land_area_guntas * 1089.0  # 1 gunta = 1089 sqft
    total_rent = total_sqft * rent_per_sqft * rent_months
    return round(total_rent, 2)

def calculate_agreement_value(land_area_str: str, free_builtup_area: float, 
                              construction_cost_per_sqft: float = 2000.0) -> float:
    """
    Calculate agreement value based on free built-up area committed to owner.
    
    Formula: free_builtup_area * construction_cost_per_sqft
    """
    agreement_value = free_builtup_area * construction_cost_per_sqft
    return round(agreement_value, 2)

def calculate_agreement_expenses(agreement_value: float) -> Dict[str, float]:
    """
    Calculate all agreement-related expenses.
    
    Returns dict with:
    - deposit
    - stamp_duty
    - registration
    - legal_charges
    - handling_charges
    - total_expenses
    """
    deposit = agreement_value * DEPOSIT_RATE
    stamp_duty = agreement_value * STAMP_DUTY_RATE
    registration = agreement_value * REGISTRATION_RATE
    legal_charges = agreement_value * LEGAL_CHARGES_RATE
    handling_charges = agreement_value * HANDLING_CHARGES_RATE
    
    total_expenses = deposit + stamp_duty + registration + legal_charges + handling_charges
    
    return {
        'deposit': round(deposit, 2),
        'stamp_duty': round(stamp_duty, 2),
        'registration': round(registration, 2),
        'legal_charges': round(legal_charges, 2),
        'handling_charges': round(handling_charges, 2),
        'total_expenses': round(total_expenses, 2)
    }

def calculate_real_value_per_acre(total_expenses: float, total_rent: float, 
                                   land_area_str: str) -> float:
    """
    Calculate real value per acre.
    
    Formula: (total_expenses + total_rent) / land_area_in_acres
    """
    land_guntas = area_to_guntas(land_area_str)
    land_acres = land_guntas / GUNTAS_PER_ACRE
    
    if land_acres == 0:
        return 0.0
    
    real_value = (total_expenses + total_rent) / land_acres
    return round(real_value, 2)
