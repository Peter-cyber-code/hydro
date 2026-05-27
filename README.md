# Water Quality Monitoring Analysis

## Project Overview

This project is a data analysis pipeline designed to monitor and evaluate water quality across multiple monitoring stations using Python.

The analysis includes:

- Data cleaning
- Descriptive statistics
- Anomaly detection
- Water Quality Index (WQI) scoring
- Data visualization

The project was built using:

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn

---

# Objectives

The main objectives of this project are:

- Monitor water quality indicators across different stations
- Detect abnormal turbidity levels
- Compare pollution levels between stations
- Compute a Water Quality Index (WQI)
- Visualize environmental trends over time

---

# Dataset

The dataset contains water quality measurements collected from multiple stations.

## Features

| Column | Description |
|---|---|
| Date | Measurement date |
| Station | Monitoring station |
| pH | Water acidity/basicity |
| Turbidity_NTU | Water turbidity level |
| TDS_mgL | Total dissolved solids |
| Temperature_C | Water temperature |
| Nitrates_mgL | Nitrate concentration |

---

# Project Structure

```text
water_quality_project/
│
├── analysis/
│   ├── __init__.py
│   ├── analysis.py
│   ├── cleaning.py
│   └── scoring.py
│
├── visualization/
│   ├── __init__.py
│   └── plots.py
│
├── data/
│   └── water_quality.csv
│
├── outputs/
│   └── figures/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Data Processing Pipeline

```text
Raw CSV Data
      ↓
Data Cleaning
      ↓
Water Quality Scoring
      ↓
Statistical Analysis
      ↓
Anomaly Detection
      ↓
Data Visualization
```

---

# Features

## Data Cleaning

- Handling missing values
- Removing impossible values
- Station-based mean imputation

## Statistical Analysis

- Descriptive statistics
- Station comparison
- Pollution ranking

## Water Quality Index (WQI)

Two scoring systems were implemented:

- Simple WQI
- Advanced WQI

## Anomaly Detection

The project detects abnormal turbidity values using statistical thresholds.

## Visualizations

Generated visualizations include:

- Water quality by station
- WQI evolution over time
- Correlation heatmap
- pH distribution
- Station comparison boxplots
- Scatter plots

---

# Example Visualizations

## Water Quality by Station

![Water Quality by Station](outputs/figures/station_scores.png)

---

## WQI Evolution Over Time

![WQI Evolution](outputs/figures/wqi_over_time.png)

---

## Water Quality Scores

![WQI Scores](outputs/figures/wqi_scores.png)

---

# Key Insights

## 1. Station B shows the lowest water quality

The analysis indicates that Station B consistently presents:
- higher turbidity,
- higher nitrate concentration,
- higher TDS values.

This suggests a higher level of pollution compared to the other monitoring stations.

---

## 2. Station C maintains the best water quality

Station C generally records:
- lower turbidity,
- lower nitrate concentration,
- stable pH values.

Its Water Quality Index (WQI) scores are consistently better than the other stations.

---

## 3. Station A presents moderate and stable conditions

Station A appears to maintain balanced water quality measurements between Stations B and C.

The station does not show severe pollution indicators and remains relatively stable over time.

---

## 4. Water quality remains relatively stable during the observation period

The temporal analysis suggests limited variation in WQI values across the recorded dates.

A larger dataset would help identify seasonal or long-term environmental trends.

---

## 5. Python can support environmental monitoring workflows

This project demonstrates how Python libraries such as pandas, NumPy, Matplotlib, and Seaborn can be used to:
- clean environmental data,
- compute quality indicators,
- detect anomalies,
- visualize water quality trends.

# Installation

Clone the repository:

```bash
git clone https://github.com/Peter-cyber-code/hydro.git
```

Move into the project directory:

```bash
cd water_quality_project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Usage

Run the project using:

```bash
python main.py
```

Generated figures will be saved in:

```text
outputs/figures/
```

---

# Technologies Used

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn

---

# Future Improvements

Possible future improvements include:

- Larger datasets
- Real-time monitoring
- Machine learning prediction models
- Streamlit dashboard
- Automated reporting
- Unit testing

---

# Author

Project created by Peter-Géni.

## Connect with me

- GitHub: https://github.com/Peter-cyber-code
- https://www.linkedin.com/in/peter-géni-iranzi-a3022b412
