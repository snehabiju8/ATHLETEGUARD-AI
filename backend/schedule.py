"""
Schedule Generator Module.
Generates weekly training schedules based on injury risk level.
"""


def generate_schedule(risk_level):
    """
    Generate a weekly training schedule based on injury risk level.
    
    Args:
        risk_level (str): 'Low', 'Medium', or 'High'
        
    Returns:
        dict: Weekly schedule with days as keys and activities as values
    """
    
    risk_level = risk_level.lower().strip()
    
    if risk_level == 'low':
        return _low_risk_schedule()
    elif risk_level == 'medium':
        return _medium_risk_schedule()
    elif risk_level == 'high':
        return _high_risk_schedule()
    else:
        return _low_risk_schedule()  # Default to low risk


def _low_risk_schedule():
    """Normal training schedule for low injury risk."""
    return {
        'Monday': 'Full body strength training (60 min)',
        'Tuesday': 'Cardio + speed drills (45 min)',
        'Wednesday': 'Recovery: Light stretching + mobility work (30 min)',
        'Thursday': 'Sport-specific skills training (60 min)',
        'Friday': 'High-intensity interval training (45 min)',
        'Saturday': 'Match or match simulation (90 min)',
        'Sunday': 'Complete rest day'
    }


def _medium_risk_schedule():
    """Reduced intensity schedule for medium injury risk."""
    return {
        'Monday': 'Strength training with reduced load (45 min)',
        'Tuesday': 'Moderate cardio (30 min)',
        'Wednesday': 'Recovery session: Foam rolling + stretching (40 min)',
        'Thursday': 'Sport-specific skills, controlled intensity (45 min)',
        'Friday': 'Light technical drills (30 min)',
        'Saturday': 'Light match practice or friendly game (60 min)',
        'Sunday': 'Complete rest day + ice bath if needed'
    }


def _high_risk_schedule():
    """Conservative schedule for high injury risk."""
    return {
        'Monday': 'Light technical drills + mobility (30 min)',
        'Tuesday': 'Rest day',
        'Wednesday': 'Gentle recovery: Stretching + breathing exercises (25 min)',
        'Thursday': 'Very light skill practice, no contact (20 min)',
        'Friday': 'Rest day',
        'Saturday': 'Light walking or swimming for recovery (30 min)',
        'Sunday': 'Complete rest day + physiotherapy'
    }


def format_schedule_for_display(schedule_dict):
    """
    Format schedule dictionary for HTML/template display.
    
    Args:
        schedule_dict (dict): Weekly schedule
        
    Returns:
        list: List of tuples (day, activity) for easy iteration
    """
    days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    return [(day, schedule_dict.get(day, 'Rest')) for day in days_order]
