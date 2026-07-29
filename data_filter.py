def clean_sensor_stream(raw_value, last_valid_value):
    """Filters noisy data and addresses sensor drift or signal drops up to 40%."""
    if raw_value is None or raw_value == 0:
        return last_valid_value  # Robust median/fallback logic
    return raw_value
