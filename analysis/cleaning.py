import numpy as np

def clean_data(df):

    df = df.copy()

    # valeurs impossibles

    df.loc[(df["pH"] < 0) | (df["pH"] > 14), "pH"] = np.nan 

    #TDS impossibles
    df.loc[df["TDS_mgL"] < 0, "TDS_mgL"] = np.nan

    # Turbidités
    df.loc[df["Turbidity_NTU"] < 0, "Turbidity_NTU"] = np.nan 

    # Nitrates
    df.loc[df["Nitrates_mgL"] < 0, "Nitrates_mgL"] = np.nan

    # Columns to clean
    columns = ["pH", "TDS_mgL", "Turbidity_NTU", "Nitrates_mgL"]

    # Remplissate des NaN par moyenne de station
    for col in columns:
        df[col] = df[col].fillna(
            df.groupby("Station")[col].transform("mean")    
        )

    return df

