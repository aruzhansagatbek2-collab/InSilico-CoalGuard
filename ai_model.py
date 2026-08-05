def predict_slagging_risk(temp, ba_ratio, moisture):
    """Simulates ML model logic for predictive slagging analysis."""
    base_risk = (ba_ratio * 150) + (temp * 0.05) + (moisture * 0.5)
    return min(round(base_risk, 2), 100.0)

def calculate_mgo_dosing(risk):
    """Calculates chemical additive mitigation parameters based on validator feedback."""
    if risk > 65:
        return round((risk * 0.05), 2)
    return 0.0

def get_operator_instructions(risk_level):
    """Generates direct actionable physical steps instead of a simple risk percentage."""
    if risk_level > 80:
        return "CRITICAL: Adjust oxygen supply (+5%), reduce furnace temp by 20C, activate MgO dosing."
    elif risk_level > 60:
        return "WARNING: Monitor Fe2O3 levels, increase secondary airflow."
    return "STABLE: Standard operating parameters maintained."
