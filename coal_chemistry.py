def calculate_base_acid_ratio(base_oxides, acid_oxides):
    """Calculates Base-to-Acid ratio for slagging index prediction."""
    if acid_oxides == 0:
        return 0
    return round((base_oxides / acid_oxides), 4)

def calculate_silica_ratio(sio2, fe2o3, cao, mgo):
    """Calculates Silica Ratio (G-index) based on academic validator recommendations."""
    denominator = sio2 + fe2o3 + cao + mgo
    if denominator == 0:
        return 0
    return round((sio2 / denominator) * 100, 2)
