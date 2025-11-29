# tasks/scoring.py
from datetime import date
from dateutil.relativedelta import relativedelta
from decimal import Decimal

def calculate_priority_score(task_data: dict) -> int:
    """
    Calculates a priority score based on Urgency, Importance, and Effort.
    """
    today = date.today()
    due_date = task_data.get('due_date', today) 
    importance = task_data.get('importance', 1)
    estimated_hours = task_data.get('estimated_hours', 1.0)
    
    # Ensure due_date is a date object if it came as a string from JSON
    if isinstance(due_date, str):
        # Simple string to date conversion (handle errors gracefully in real app)
        try:
            from datetime import datetime
            due_date = datetime.strptime(due_date, '%Y-%m-%d').date()
        except ValueError:
            due_date = today # Default to today if format is wrong

    # --- 1. Calculate Urgency Factor (Higher score for closer date) ---
    if due_date <= today:
        # Due today or past due: highest urgency
        urgency_factor = 100 
    else:
        # Days until due
        days_until_due = (due_date - today).days
        
        # Simple inverse scaling: closer tasks get higher factor.
        if days_until_due > 0:
            urgency_factor = max(1, 100 - (days_until_due * 5)) 
        else:
            urgency_factor = 1 

    # --- 2. Calculate Final Score ---
    # Weight Importance (1-10)
    weighted_importance = importance / 10.0 
    
    # Effort Factor (Inverse of estimated hours, minimum 0.5 for safe division)
    effort_factor = 1.0 / max(0.5, estimated_hours)
    
    # Final Score Calculation
    final_score = (urgency_factor * weighted_importance * effort_factor)
    
    # Return the score as an integer
    return int(final_score)