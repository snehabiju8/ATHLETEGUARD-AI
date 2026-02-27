"""
Athlete Injury Risk Prediction Logic Module.

This module provides rule-based injury risk prediction for athletes based on
physical metrics and training parameters. It calculates a risk score using
weighted formulas and returns classifications (Low/Moderate/High) with
recommendations.

Risk factors considered:
- Training load and intensity
- Recovery metrics (sleep duration)
- Fatigue levels
- Heart rate and cardiovascular stress
- Previous injury history
- Age and BMI factors
"""

import math


def predict_injury_risk(data: dict) -> dict:
    """
    Predict athlete injury risk based on training and recovery metrics.
    
    This function uses a weighted algorithm to calculate injury risk from
    multiple factors. It's suitable for academic projects and provides
    realistic but simple (non-ML) predictions.
    
    Args:
        data (dict): Dictionary containing athlete metrics. Can include:
            - workload (float): Weekly training hours (0-20)
            - sleep (float): Average daily sleep hours (0-12)
            - fatigue (float): Fatigue level (0-100, where 100 is exhausted)
            - heart_rate (int): Resting heart rate (bpm, typical 40-100)
            
            Optional (if available):
            - age (int): Athlete age (years)
            - bmi (float): Body mass index (kg/m²)
            - previous_injuries (int): Number of past injuries
            - training_frequency (int): Training sessions per week
            - sport (str): Type of sport
    
    Returns:
        dict: Injury risk assessment containing:
            {
                "risk_level": str,           # "Low", "Moderate", or "High"
                "score": float,              # Risk score 0-100
                "recommendation": str,       # Personalized advice
                "injury_region": str,        # Predicted injury area
                "injury_cause": str          # Main risk factor
            }
    
    Example:
        >>> data = {
        ...     'workload': 15,
        ...     'sleep': 7,
        ...     'fatigue': 65,
        ...     'heart_rate': 58
        ... }
        >>> result = predict_injury_risk(data)
        >>> print(result['risk_level'])
        'Moderate'
    """
    
    # Extract data with defaults
    workload = data.get('workload', 10.0)  # hours per week
    sleep = data.get('sleep', 7.0)  # hours per day
    fatigue = data.get('fatigue', 50.0)  # 0-100 scale
    heart_rate = data.get('heart_rate', 70)  # bpm
    
    # Optional factors for enhanced prediction
    age = data.get('age', 25)
    bmi = data.get('bmi', 24.0)
    previous_injuries = data.get('previous_injuries', 0)
    training_frequency = data.get('training_frequency', 5)
    
    # =========================================================================
    # COMPONENT 1: Workload Risk
    # =========================================================================
    # High workload without adequate recovery increases injury risk
    # Optimal range: 8-15 hours/week
    workload_risk = _calculate_workload_risk(workload)
    
    # =========================================================================
    # COMPONENT 2: Recovery Deficit Risk
    # =========================================================================
    # Inadequate sleep impairs muscle recovery and immune function
    # Optimal range: 7-9 hours/day
    recovery_risk = _calculate_recovery_risk(sleep, fatigue)
    
    # =========================================================================
    # COMPONENT 3: Cardiovascular Stress Risk
    # =========================================================================
    # Elevated resting heart rate indicates inadequate recovery
    # Healthy range: 40-60 bpm (athletes), 60-80 bpm (general)
    cv_risk = _calculate_cardiovascular_risk(heart_rate, age)
    
    # =========================================================================
    # COMPONENT 4: Historical & Personal Risk Factors
    # =========================================================================
    # Age and BMI affect injury susceptibility
    # Previous injuries increase re-injury risk
    personal_risk = _calculate_personal_risk(age, bmi, previous_injuries)
    
    # =========================================================================
    # COMBINED RISK SCORE (Weighted Average)
    # =========================================================================
    # Weights reflect importance of each factor
    weights = {
        'workload': 0.35,           # 35% - Training load is primary factor
        'recovery': 0.30,           # 30% - Recovery is critical
        'cardiovascular': 0.20,     # 20% - Heart rate indicates readiness
        'personal': 0.15            # 15% - Age/BMI/history
    }
    
    combined_score = (
        workload_risk * weights['workload'] +
        recovery_risk * weights['recovery'] +
        cv_risk * weights['cardiovascular'] +
        personal_risk * weights['personal']
    )
    
    # Round to 2 decimal places
    risk_score = round(combined_score, 2)
    
    # =========================================================================
    # RISK CLASSIFICATION
    # =========================================================================
    risk_level, injury_region, injury_cause = _classify_risk(
        risk_score, workload_risk, recovery_risk, cv_risk, personal_risk
    )
    
    # =========================================================================
    # PERSONALIZED RECOMMENDATION
    # =========================================================================
    recommendation = _get_recommendation(risk_level, injury_cause, sleep, fatigue)
    
    # =========================================================================
    # RETURN RESULTS
    # =========================================================================
    return {
        'risk_level': risk_level,
        'score': risk_score,
        'recommendation': recommendation,
        'injury_region': injury_region,
        'injury_cause': injury_cause
    }


def _calculate_workload_risk(workload: float) -> float:
    """
    Calculate injury risk from training workload.
    
    Low workload (< 6 hrs/week): 20 points (under-training risk)
    Optimal (8-15 hrs/week): 30-40 points (low risk)
    High workload (15-20 hrs/week): 60-75 points (moderate-high risk)
    Excessive (> 20 hrs/week): 85-95 points (very high risk)
    
    Args:
        workload (float): Weekly training hours
        
    Returns:
        float: Risk score 0-100
    """
    if workload < 6:
        # Under-training can lead to deconditioning
        return 25
    elif workload < 8:
        return 30
    elif workload <= 15:
        # Optimal training range
        return 35 + (workload - 8) * 1.67  # Gradual increase
    elif workload <= 20:
        # High workload requires good recovery
        return 60 + (workload - 15) * 3  # Steeper increase
    else:
        # Excessive workload
        return 85 + min((workload - 20) * 2, 10)  # Cap at 95


def _calculate_recovery_risk(sleep: float, fatigue: float) -> float:
    """
    Calculate injury risk from inadequate recovery.
    
    Factors:
    - Sleep duration (< 6 hrs or > 10 hrs is risky)
    - Fatigue level (0-100 scale, higher = more fatigued)
    
    Args:
        sleep (float): Average daily sleep hours
        fatigue (float): Fatigue level 0-100
        
    Returns:
        float: Risk score 0-100
    """
    # Sleep component (optimal: 7-9 hours)
    if sleep < 5:
        sleep_risk = 85
    elif sleep < 6:
        sleep_risk = 70
    elif sleep < 7:
        sleep_risk = 55
    elif sleep <= 9:
        sleep_risk = 25  # Optimal range
    elif sleep <= 10:
        sleep_risk = 40
    else:
        sleep_risk = 60  # Over-sleeping can indicate illness
    
    # Fatigue component (0-100 scale)
    # 0-30: Low fatigue (25 risk)
    # 30-60: Moderate fatigue (45 risk)
    # 60-80: High fatigue (70 risk)
    # 80+: Severe fatigue (90 risk)
    if fatigue < 30:
        fatigue_risk = 25
    elif fatigue < 60:
        fatigue_risk = 25 + (fatigue - 30) * 0.67  # Gradual increase
    elif fatigue < 80:
        fatigue_risk = 50 + (fatigue - 60) * 1.0
    else:
        fatigue_risk = 70 + (fatigue - 80) * 1.25
    
    # Combined recovery risk (average of sleep and fatigue)
    return (sleep_risk + fatigue_risk) / 2


def _calculate_cardiovascular_risk(heart_rate: int, age: int) -> float:
    """
    Calculate injury risk from cardiovascular stress.
    
    Resting heart rate (RHR) indicates recovery status:
    - Normal RHR for athletes: 40-60 bpm
    - Elevated RHR suggests: poor recovery, overtraining, illness
    
    Age adjustment: RHR increases naturally with age
    
    Args:
        heart_rate (int): Resting heart rate (bpm)
        age (int): Athlete age (years)
        
    Returns:
        float: Risk score 0-100
    """
    # Adjusted baseline RHR by age (rough estimates)
    # Athletes are typically 10-15 bpm lower than general population
    if age < 20:
        baseline_hr = 50
    elif age < 30:
        baseline_hr = 55
    elif age < 40:
        baseline_hr = 60
    else:
        baseline_hr = 65
    
    # Calculate deviation from baseline
    hr_deviation = heart_rate - baseline_hr
    
    if hr_deviation <= 0:
        # Well-recovered
        return 20
    elif hr_deviation <= 5:
        # Slightly elevated, acceptable
        return 30
    elif hr_deviation <= 10:
        # Moderately elevated, needs attention
        return 50
    elif hr_deviation <= 15:
        # High elevation, overtraining indicators
        return 70
    else:
        # Severe elevation, significant recovery deficit
        return 85 + min(hr_deviation - 15, 10)


def _calculate_personal_risk(age: int, bmi: float, previous_injuries: int) -> float:
    """
    Calculate injury risk from personal factors.
    
    Factors:
    - Age: Older athletes (>35) have higher injury risk
    - BMI: Very high/low BMI increases risk
    - Previous injuries: History of injury increases re-injury risk
    
    Args:
        age (int): Athlete age
        bmi (float): Body mass index
        previous_injuries (int): Number of past injuries
        
    Returns:
        float: Risk score 0-100
    """
    # Age component (optimal: 20-35 years)
    if age < 18:
        age_risk = 35  # Young athletes have growth/development risks
    elif age < 25:
        age_risk = 25  # Optimal range
    elif age < 35:
        age_risk = 30
    elif age < 45:
        age_risk = 45  # Recovery slows
    else:
        age_risk = 60  # Significant age-related risk
    
    # BMI component (optimal: 18.5-24.9)
    if bmi < 18.5:
        bmi_risk = 40  # Underweight, possibly under-conditioned
    elif bmi <= 24.9:
        bmi_risk = 25  # Optimal range
    elif bmi <= 29.9:
        bmi_risk = 40  # Overweight
    elif bmi <= 34.9:
        bmi_risk = 65  # Obese
    else:
        bmi_risk = 85  # Severely obese
    
    # Previous injury component
    # Each previous injury increases re-injury risk by ~15 points
    # But caps at 80 (other factors still matter)
    injury_risk = 20 + (previous_injuries * 15)
    injury_risk = min(injury_risk, 80)
    
    # Combined personal risk (weighted average)
    return (age_risk * 0.3 + bmi_risk * 0.35 + injury_risk * 0.35)


def _classify_risk(
    score: float,
    workload_risk: float,
    recovery_risk: float,
    cv_risk: float,
    personal_risk: float
) -> tuple:
    """
    Classify risk level and identify primary risk factor.
    
    Args:
        score (float): Combined risk score (0-100)
        workload_risk (float): Workload component score
        recovery_risk (float): Recovery component score
        cv_risk (float): Cardiovascular component score
        personal_risk (float): Personal factor score
        
    Returns:
        tuple: (risk_level, injury_region, injury_cause)
    """
    # Determine risk level
    if score < 40:
        risk_level = 'Low'
    elif score < 65:
        risk_level = 'Moderate'
    else:
        risk_level = 'High'
    
    # Identify primary risk factor (highest component)
    risk_factors = {
        'workload': workload_risk,
        'recovery': recovery_risk,
        'cardiovascular': cv_risk,
        'personal': personal_risk
    }
    
    primary_factor = max(risk_factors, key=risk_factors.get)
    
    # Map primary factor to injury region and cause
    injury_mapping = {
        'workload': ('General Muscles', 'Overtraining / High workload'),
        'recovery': ('Muscle Groups', 'Inadequate recovery / Sleep deficit'),
        'cardiovascular': ('Cardiovascular System', 'Overtraining stress'),
        'personal': ('Age-Related Areas', 'Age, BMI, or previous injury history')
    }
    
    injury_region, injury_cause = injury_mapping[primary_factor]
    
    return risk_level, injury_region, injury_cause


def _get_recommendation(
    risk_level: str,
    injury_cause: str,
    sleep: float,
    fatigue: float
) -> str:
    """
    Generate personalized recommendation based on risk level and primary cause.
    
    Args:
        risk_level (str): 'Low', 'Moderate', or 'High'
        injury_cause (str): Primary risk factor
        sleep (float): Current sleep hours
        fatigue (float): Current fatigue level (0-100)
        
    Returns:
        str: Personalized recommendation text
    """
    if risk_level == 'Low':
        return (
            "Your injury risk is LOW. Continue current training routine. "
            "Maintain consistent sleep (7-9 hours), warm up before training, "
            "and include regular stretching and mobility work."
        )
    
    elif risk_level == 'Moderate':
        if 'recovery' in injury_cause.lower():
            return (
                "Your injury risk is MODERATE, primarily due to recovery deficit. "
                f"Current sleep: {sleep}h/day. Increase sleep to 8-9 hours daily. "
                "Add 1-2 rest days to your weekly schedule. "
                "Include foam rolling and stretching sessions."
            )
        elif 'overtraining' in injury_cause.lower():
            return (
                "Your injury risk is MODERATE due to high training load. "
                "Reduce weekly training hours by 15-20%. "
                "Add active recovery days (light walking, swimming). "
                "Ensure proper nutrition post-training."
            )
        else:
            return (
                "Your injury risk is MODERATE. Review training intensity and recovery. "
                "Prioritize sleep (7-9 hours), stay hydrated, and allow 48 hours "
                "between intense sessions for same muscle groups."
            )
    
    else:  # High risk
        if 'recovery' in injury_cause.lower():
            return (
                "⚠️ Your injury risk is HIGH due to severe recovery deficit. "
                f"Critical issues: Low sleep ({sleep}h/day), High fatigue ({fatigue}/100). "
                "IMMEDIATE ACTIONS: Increase sleep to 9+ hours, "
                "reduce training load by 30-40%, "
                "consider physiotherapy assessment."
            )
        elif 'overtraining' in injury_cause.lower():
            return (
                "⚠️ Your injury risk is HIGH due to excessive training load. "
                "IMMEDIATE ACTIONS: Reduce training frequency by 30%, "
                "introduce 2-3 complete rest days weekly, "
                "prioritize recovery (ice baths, massage), "
                "schedule medical check-up before resuming intense training."
            )
        else:
            return (
                "⚠️ Your injury risk is HIGH. Multiple risk factors detected. "
                "IMMEDIATE ACTIONS: Take 3-5 days complete rest, "
                "increase sleep to 9+ hours daily, "
                "see a sports medicine physician or physiotherapist, "
                "follow prescribed recovery protocol before returning to training."
            )
