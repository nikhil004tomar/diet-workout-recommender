def calorie_predictor(age: int, weight_kg: float, height_cm: float = None, gender: str = "female", goal: str = "maintain") -> int:
    """
    Accurate calorie estimator using Mifflin–St Jeor BMR formula.
    Handles missing height or gender safely.
    Converts inputs to correct numeric types to avoid TypeErrors.
    """

    # --- Convert inputs to numeric types safely ---
    try:
        age = int(age)
        weight_kg = float(weight_kg)
        if height_cm is None:
            height_cm = 170  # default height
        else:
            height_cm = float(height_cm)
    except (ValueError, TypeError):
        raise ValueError("age, weight, and height must be numeric values")

    # Provide default gender if missing
    if not gender:
        gender = "female"

    # --- BMR (Basal Metabolic Rate) ---
    if gender.lower() in ["male", "m"]:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
    else:  # female
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161

    # --- Activity factor (light activity assumed) ---
    tdee = bmr * 1.375

    # --- Goal Adjustment ---
    if goal.lower() == "gain":
        tdee += 300
    elif goal.lower() == "lose":
        tdee -= 300

    return int(round(tdee))
