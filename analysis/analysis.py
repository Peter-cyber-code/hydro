import pandas as pd


# chargeons les données 
"""df = pd.read_csv("data/water_quality.csv")

print(df.head()) # affichons les cinq premieres lignes


# structure des données
print(df.shape)
print(df.columns)

print(df.dtypes) # type de données

print(df.isnull().sum()) # la somme des valeurs manquants pour chaque colonne

print(df.duplicated().sum()) # la somme des doublons sur les lignes

print(df.describe()) # statistiques rapides"""


def most_polluted_station(df):
    stations_scores = (
        df.groupby("Station")["WQI_advanced"].mean().sort_values(ascending=False)
    )

    return stations_scores

def detect_turbidity_anomalies(df):

    mean_turb = df["Turbidity_NTU"].mean()

    std_turb = df["Turbidity_NTU"].std()

    threshold = mean_turb + 2 * std_turb

    df["turbidity_flag"] = (
        df["Turbidity_NTU"] > threshold
    )

    return df 

def compute_statistics(df):
    return df.describe()

