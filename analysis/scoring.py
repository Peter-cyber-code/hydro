import pandas as pd

"""WQI (Water Quality Index) simple"""

def water_quality_score(row):
    
    score = 0

    # pH
    if row["pH"] < 6 or row["pH"] > 8.5:
        score += 1

    # Turbidity
    if row["Turbidity_NTU"] > 5:
        score += 1

    # Nitrates
    if row["Nitrates_mgL"] > 5:
        score += 1

    # TDS
    if row["TDS_mgL"] > 300:
        score += 1

    return score 


"""WQI avancé"""

def calculate_ph_score(ph):

    if 6.5 <= ph <= 8.5:
        return 0
    
    return abs(ph - 7)

def calculate_turbidity_score(turb):
    return turb / 5

def calculate_nitrate_score(nitrate):
    return nitrate / 5

def calculate_tds_score(tds):
    return tds / 300


"""SCORES PAR CATEGORIE"""

def calculate_physical_score(row):
    return (
        calculate_turbidity_score(row["Turbidity_NTU"])
    )

def calculate_chemical_score(row):
    return (
        calculate_ph_score(row["pH"]) 
        + calculate_nitrate_score(row["Nitrates_mgL"])
        + calculate_tds_score(row["TDS_mgL"])
    ) / 3


"""WQI GLOBAL"""

def calculate_global_wqi(row):

    physical = calculate_physical_score(row)
    chemical = calculate_chemical_score(row)

    return (physical + chemical) / 2


"""FONCTION PRINCIPALE"""

def compute_score(df):
    """
    Compute descriptive statistics for water quality data.
    """

    # WQI simple
    df["WQI_score"] = df.apply(
        water_quality_score, axis=1
    )

    # WQI avancé
    df["WQI_advanced"] = df.apply(
        calculate_global_wqi, axis=1
    )

    return df
