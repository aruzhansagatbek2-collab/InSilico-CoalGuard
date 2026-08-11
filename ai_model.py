def predict_slagging_risk(temp, ba_ratio, moisture):
    """Simulates ML model logic for predictive slagging analysis."""
    base_risk = (ba_ratio * 150) + (temp * 0.05) + (moisture * 0.5)
    return min(round(base_risk, 2), 100.0)
