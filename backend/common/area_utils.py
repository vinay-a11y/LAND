"""Area parsing and conversion utilities for land calculations."""
import re
from typing import Tuple

# 1 Acre = 40 Guntas (standard in India)
GUNTAS_PER_ACRE = 40

def parse_area_string(area_str: str) -> Tuple[float, float]:
    """
    Parse area string like '5 acres 20 guntas' or '5A 20G' or '5.5 acres'
    Returns: (acres, guntas) as floats
    """
    if not area_str:
        return 0.0, 0.0
    
    area_str = area_str.lower().strip()
    acres = 0.0
    guntas = 0.0
    
    # Pattern 1: "5 acres 20 guntas" or "5 acre 20 gunta"
    pattern1 = r'(\d+\.?\d*)\s*(?:acres?|a)(?:\s+(\d+\.?\d*)\s*(?:guntas?|g))?'
    match = re.search(pattern1, area_str)
    if match:
        acres = float(match.group(1))
        if match.group(2):
            guntas = float(match.group(2))
        return acres, guntas
    
    # Pattern 2: Just guntas "25 guntas" or "25G"
    pattern2 = r'^(\d+\.?\d*)\s*(?:guntas?|g)$'
    match = re.search(pattern2, area_str)
    if match:
        guntas = float(match.group(1))
        return 0.0, guntas
    
    # Pattern 3: Just acres "5.5 acres" or "5.5A"
    pattern3 = r'^(\d+\.?\d*)\s*(?:acres?|a)?$'
    match = re.search(pattern3, area_str)
    if match:
        acres = float(match.group(1))
        return acres, 0.0
    
    return 0.0, 0.0

def area_to_guntas(area_str: str) -> float:
    """
    Convert any area string to total guntas.
    Example: '2 acres 15 guntas' -> 95.0 guntas
    """
    acres, guntas = parse_area_string(area_str)
    return (acres * GUNTAS_PER_ACRE) + guntas

def guntas_to_acres_string(total_guntas: float) -> str:
    """
    Convert guntas back to readable string.
    Example: 95.0 -> '2 acres 15 guntas'
    """
    if total_guntas == 0:
        return '0 guntas'
    
    acres = int(total_guntas // GUNTAS_PER_ACRE)
    guntas = round(total_guntas % GUNTAS_PER_ACRE, 2)
    
    if acres == 0:
        return f'{guntas} guntas'
    elif guntas == 0:
        return f'{acres} acres'
    else:
        return f'{acres} acres {guntas} guntas'

def sqft_from_guntas(guntas: float) -> float:
    """
    Convert guntas to square feet.
    1 gunta = 1089 sq ft (approximately)
    """
    return guntas * 1089.0

def guntas_from_sqft(sqft: float) -> float:
    """
    Convert square feet to guntas.
    """
    return sqft / 1089.0
