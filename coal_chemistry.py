def calculate_base_acid_ratio(base_oxides, acid_oxides):
    """Calculates Base-to-Acid ratio for slagging index prediction."""
    if acid_oxides == 0:
        return 0
    return round((base_oxides / acid_oxides), 4)
