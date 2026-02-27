"""
Diet Plan Generator Module.
Generates personalized diet plans based on injury risk level and injury region.
"""


def generate_diet_plan(risk_level, injury_region=None):
    """
    Generate a daily diet plan based on injury risk level and injury region.
    
    Args:
        risk_level (str): 'Low', 'Medium', or 'High'
        injury_region (str): Body region (e.g., 'knee', 'shoulder', 'spine', etc.)
        
    Returns:
        dict: Diet plan with meals and hydration advice
    """
    
    risk_level = risk_level.lower().strip()
    
    if risk_level == 'low':
        diet = _low_risk_diet()
    elif risk_level == 'medium':
        diet = _medium_risk_diet()
    elif risk_level == 'high':
        diet = _high_risk_diet()
    else:
        diet = _low_risk_diet()
    
    # Add region-specific recommendations
    if injury_region:
        region_advice = _get_region_specific_advice(injury_region)
        diet['Regional Focus'] = region_advice
    
    return diet


def _low_risk_diet():
    """Balanced athlete diet for low injury risk."""
    return {
        'Breakfast': 'Oatmeal with berries, almonds, and honey + whole grain toast with almond butter',
        'Mid-Morning Snack': 'Greek yogurt with granola and banana',
        'Lunch': 'Grilled chicken breast with brown rice, steamed broccoli, and olive oil dressing',
        'Afternoon Snack': 'Apple with peanut butter and a handful of walnuts',
        'Dinner': 'Salmon fillet with sweet potato and green salad',
        'Evening': 'Casein shake or cottage cheese with honey',
        'Hydration': 'Drink 3-4 liters of water daily. Add electrolyte drink during/after training.',
        'Supplements': 'Multivitamin, Omega-3 (optional)',
        'Caloric Target': '2500-3000 kcal/day (adjust based on activity)'
    }


def _medium_risk_diet():
    """High-protein, anti-inflammatory diet for medium risk."""
    return {
        'Breakfast': 'Protein pancakes (eggs + banana) with berries and chia seeds',
        'Mid-Morning Snack': 'Protein bar + orange juice',
        'Lunch': 'Lean turkey with quinoa, turmeric roasted vegetables, and lemon-oil dressing',
        'Afternoon Snack': 'Greek yogurt with granola and blueberries',
        'Dinner': 'Baked tilapia with sweet potato and spinach sautéed in olive oil',
        'Evening': 'Casein or whey protein shake with almond milk',
        'Hydration': 'Drink 4 liters of water daily. Include electrolyte drink and tart cherry juice.',
        'Anti-inflammatory Foods': 'Turmeric, ginger, green tea, fatty fish (omega-3)',
        'Protein Target': '1.6-2g per kg bodyweight',
        'Caloric Target': '2800-3200 kcal/day'
    }


def _high_risk_diet():
    """Recovery-focused, protein-rich diet for high injury risk."""
    return {
        'Breakfast': 'Scrambled eggs (3), whole grain toast, avocado, and berries + BCAAs',
        'Mid-Morning Snack': 'Protein shake (whey isolate) with banana and honey',
        'Lunch': 'Grilled chicken breast (200g) with white rice, steamed carrots, and olive oil',
        'Afternoon Snack': 'Greek yogurt (250g) with honey and almonds',
        'Dinner': 'Lean beef (150g) with sweet potato, broccoli, and olive oil',
        'Evening': 'Casein protein shake with tart cherry juice (anti-inflammatory)',
        'Hydration': 'Drink 4-5 liters of water daily. Electrolyte drink after any activity.',
        'Recovery Emphasis': 'Tart cherry juice, turmeric milk, ginger tea',
        'Protein Target': '2.0-2.5g per kg bodyweight',
        'Caloric Target': '3000-3500 kcal/day (for recovery and repair)',
        'Additional': 'Consider omega-3 supplementation and collagen peptides'
    }


def _get_region_specific_advice(injury_region):
    """
    Get region-specific nutritional advice.
    
    Args:
        injury_region (str): Body region (e.g., 'knee', 'shoulder', 'spine')
        
    Returns:
        str: Specific advice for the injury region
    """
    
    region_advice = {
        'knee': 'Focus on collagen, glucosamine, and vitamin C for joint cartilage repair. Include ginger and turmeric for anti-inflammatory benefits.',
        'shoulder': 'Emphasize rotator cuff recovery with adequate protein and omega-3s. Include zinc and magnesium for muscle function.',
        'ankle': 'High protein intake for ligament recovery. Include vitamin C, zinc, and collagen peptides.',
        'spine': 'Focus on calcium, vitamin D, and magnesium for bone health. Include anti-inflammatory foods and adequate hydration.',
        'hip': 'Adequate protein and healthy fats (omega-3) for joint lubrication. Include turmeric and ginger.',
        'muscle': 'High protein intake (2-2.5g/kg) for muscle repair. Include BCAAs and adequate carbs for recovery.',
        'concussion': 'Omega-3s for brain health, adequate hydration, and electrolytes. Avoid heavy processed foods.',
        'general': 'Maintain balanced macronutrients (proteins, carbs, fats) and stay hydrated.'
    }
    
    return region_advice.get(injury_region.lower(), region_advice['general'])


def format_diet_for_display(diet_dict):
    """
    Format diet plan for HTML/template display.
    
    Args:
        diet_dict (dict): Diet plan dictionary
        
    Returns:
        list: List of tuples (category, content) for easy iteration
    """
    return [(key, value) for key, value in diet_dict.items()]
