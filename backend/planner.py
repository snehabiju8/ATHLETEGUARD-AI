"""
Main Planner Module.
Orchestrates injury prediction, training schedule generation, and diet planning.
"""

from schedule import generate_schedule, format_schedule_for_display
from diet import generate_diet_plan, format_diet_for_display
from logic import predict_injury_risk, predict_risk  # alias same function, use either name


def generate_complete_plan(user_features):
    """
    Generate a complete personalized plan (prediction + schedule + diet).
    
    Args:
        user_features (dict): Dictionary containing user metrics
            - age (int)
            - weight (float)
            - height (float)
            - bmi (float)
            - training_frequency (int): hours per week
            - previous_injuries (int): count
            - sport (str)
            
    Returns:
        dict: Complete plan with injury prediction, schedule, and diet
    """
    
    # Step 1: Predict injury risk and region
    # we can call predict_risk (alias) for clarity
    injury_prediction = predict_risk(user_features)

    risk_level = injury_prediction.get('risk_level', 'Low')
    injury_region = injury_prediction.get('injury_region', 'General')
    injury_cause = injury_prediction.get('injury_cause', 'Unknown')
    
    # Step 2: Generate training schedule
    training_schedule = generate_schedule(risk_level)
    schedule_formatted = format_schedule_for_display(training_schedule)
    
    # Step 3: Generate diet plan
    diet_plan = generate_diet_plan(risk_level, injury_region)
    diet_formatted = format_diet_for_display(diet_plan)
    
    # Step 4: Compile complete plan
    complete_plan = {
        'injury_risk': risk_level,
        'injury_region': injury_region,
        'injury_cause': injury_cause,
        'training_schedule': schedule_formatted,
        'diet_plan': diet_formatted,
        'raw_schedule': training_schedule,
        'raw_diet': diet_plan
    }
    
    return complete_plan


def get_plan_summary(complete_plan):
    """
    Get a brief text summary of the plan for quick reference.
    
    Args:
        complete_plan (dict): Complete plan from generate_complete_plan()
        
    Returns:
        dict: Summary information
    """
    
    risk_level = complete_plan.get('injury_risk', 'Unknown')
    injury_region = complete_plan.get('injury_region', 'Unknown')
    injury_cause = complete_plan.get('injury_cause', 'Unknown')
    
    summary_text = f"Risk Level: {risk_level} | Affected Area: {injury_region} | Cause: {injury_cause}"
    
    return {
        'summary': summary_text,
        'risk_level': risk_level,
        'injury_region': injury_region,
        'injury_cause': injury_cause
    }
