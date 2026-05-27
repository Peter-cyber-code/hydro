import matplotlib.pyplot as plt
import seaborn as sns 

"""BAR CHART"""

def plot_station_scores(df):


    sns.set_style("whitegrid")
    station_score = (
        df.groupby("Station")["WQI_advanced"].mean()
    )

    plt.figure(figsize=(6, 4))

    station_score.plot(
        kind="bar",
        color=["green", "red", "blue"]
    )

    plt.title("Water Quality by Station")

    plt.ylabel("WQI - Water Quality Index")
    plt.xlabel("Station")

    plt.tight_layout()
    plt.savefig("outputs/figures/station_scores.png")
    
    plt.close()



"""Evolution TEMPORELLE"""

def plot_wqi_over_time(df):

    plt.figure(figsize=(10, 7))

    for station in df["Station"].unique():

        station_data = df[df["Station"] == station]

        station_data = station_data.sort_values("Date")

        plt.plot(
            station_data["Date"],
            station_data["WQI_advanced"],
            marker="o",
            label=f"Station {station}"
        )

    plt.title("WQI Evolution Over Time")

    plt.xlabel("Date")
    plt.ylabel("WQI")

    plt.legend()

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/figures/wqi_over_time.png")

    plt.close()



"""HEATMAP"""

def plot_correlation_heatmap(df):

    sns.set_style("whitegrid")

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()
    plt.savefig("outputs/figures/wqi_scores.png")
    
    plt.close()
    