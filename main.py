import pandas as pd

from analysis.cleaning import clean_data
from analysis.scoring import compute_score
from visualization.plots import (
    plot_station_scores,
    plot_wqi_over_time,
    plot_correlation_heatmap
    )
from analysis.analysis import (
    most_polluted_station,
    detect_turbidity_anomalies,
    compute_statistics
)

#Charger données
df = pd.read_csv("data/water_quality.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Nettoyage
df = clean_data(df)

# calcul scores
df = compute_score(df)



# Analyse 

df = detect_turbidity_anomalies(df)

print("\n ==== STATISTIQUES === ")

print(compute_statistics(df))

print("\n=== STATIONS LES PLUS POLLUEES ===\n")

print(most_polluted_station(df))

# visualization

plot_station_scores(df)
plot_wqi_over_time(df)
plot_correlation_heatmap(df)



