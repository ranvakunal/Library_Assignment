# taxi_trip_analysis

Session 15 – Exploratory Data Analysis (EDA) Part 2: Auto-EDA + Case Study Setup

## Dataset
- Source: seaborn `taxis`
- Sample: 3000 rows, `random_state=42`

## Strongest relationship (ignoring `total`)
**distance ↔ fare**  correlation ≈ **0.919**

## Folder structure
```
taxi_trip_analysis/
├── notebooks/
│   └── taxi_autoeda.ipynb
├── reports/
│   ├── taxi_profile.html              # ydata-profiling
│   ├── taxi_sweetviz_cash_vs_other.html
│   ├── dtale_correlations.png
│   └── taxi_corr_check.png
├── data/
│   └── processed/
│       └── taxi_sample.csv
└── README.md
```

## How to run
```bash
pip install ydata-profiling sweetviz dtale seaborn matplotlib
jupyter notebook notebooks/taxi_autoeda.ipynb
# Kernel → Restart & Run All
```

## Tools used
- **ydata-profiling** – full automated profile report ("Taxi Trips Profile")
- **Sweetviz** – Cash vs Other payment comparison (target = fare)
- **D-Tale** – interactive exploration (Correlations + Describe)
- **seaborn / pandas** – correlation confirmation
