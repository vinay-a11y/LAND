"""Date calculation utilities for agreements and projects."""
from datetime import datetime, timedelta
from typing import Optional

def calculate_development_end_date(start_date: datetime, development_months: int) -> datetime:
    """
    Calculate development end date by adding months to start date.
    """
    # Add months (approximate - 30 days per month for simplicity)
    end_date = start_date + timedelta(days=development_months * 30)
    return end_date

def calculate_rent_months(start_date: datetime, end_date: datetime, 
                          possession_given: bool, possession_date: Optional[datetime] = None) -> int:
    """
    Calculate number of months for which rent is applicable.
    
    Rules:
    - If possession given: rent stops at possession_date
    - If possession not given: rent applies for full development period
    """
    if possession_given and possession_date:
        # Rent only till possession date
        if possession_date < start_date:
            return 0
        if possession_date > end_date:
            # Rent for full period
            delta = end_date - start_date
        else:
            # Rent till possession date
            delta = possession_date - start_date
    else:
        # No possession given - rent for full development period
        delta = end_date - start_date
    
    # Convert days to months (approximate)
    months = int(delta.days / 30)
    return max(0, months)

def months_between(start: datetime, end: datetime) -> int:
    """
    Calculate months between two dates.
    """
    delta = end - start
    return max(0, int(delta.days / 30))
