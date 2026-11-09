# Session 10: Data Visualization: Matplotlib (Part 1)

This folder contains the complete, production-grade implementation for **Session 10 - Data Visualization: Matplotlib (Part 1)** of the Data Science Analysis Portfolio.

---

## 📁 Repository Structure

```text
ds_analysis_portfolio/
├── README.md
├── s04_society_collect/
├── s05_fest_collect/
├── s06_bike_cleaning/
├── s07_bike_outliers/
├── s08_bike_duplicates/
├── s09_upi_dates/
└── s10_auto_trips/
    ├── auto_trips.ipynb       # Main Jupyter Notebook with pre-executed code & chart outputs
    ├── auto_trips.py          # Standalone end-to-end Python script
    ├── auto_trips.csv         # 600-row auto-rickshaw fleet trips dataset
    ├── daily_fare_line.png    # Task 1: Daily total fare line chart
    ├── fare_vs_distance.png   # Task 2: Distance vs. fare scatter chart with dual series
    ├── trips_per_area.png     # Task 3: Trips per area bar chart with custom colors
    ├── fare_hist.png          # Task 4: Fare distribution histogram with mean reference line
    └── README.md              # Project documentation & visualization guide
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: Fleet Trip Synthesis & Daily Fare Line Plot
- **Simulation (Seed: 42):** 600 trips across 30 days of April 2025 (`2025-04-01` to `2025-04-30`).
- **Fare Model:** $\text{fare\_inr} = \text{round}(30 + 14 \times \text{distance} + \text{noise}_{[-15, 25]})$.
- **Aggregation:** Ingested with `trip_date` as index and aggregated with `.resample('D').sum()`.
- **Visualization:** Styled line chart with markers, grid, labels, and title.
- **Export:** Saved to [`daily_fare_line.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s10_auto_trips/daily_fare_line.png).

---

### 2. Task 2: Distance vs. Fare Dual-Series Scatter Plot
- **Series Segmentation:**
  - Trips $\le 5\text{ km}$: Rendered in **orange** (`alpha=0.6`, label: "Trips <= 5 km").
  - Trips $> 5\text{ km}$: Rendered in **teal** (`alpha=0.6`, label: "Longer Trips (> 5 km)").
- **Styling:** Custom `figsize=(8, 5)`, grid, legend, and axis labels.
- **Best Practice Applied:** `plt.savefig()` invoked prior to `plt.show()` to avoid blank canvas exports.
- **Export:** Saved to [`fare_vs_distance.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s10_auto_trips/fare_vs_distance.png).

---

### 3. Task 3: Category Frequency Bar Chart with Custom Palette
- **Frequency Aggregation:** Extracted with `.value_counts()` across 5 operational zones in Ahmedabad:
  - `Navrangpura`, `Paldi`, `Satellite`, `Maninagar`, `Vastrapur`
- **Object-Oriented Matplotlib:** Created with `fig, ax = plt.subplots(figsize=(8, 5))` and `ax.bar`.
- **Styling:** Distinct color per bar, direct bar value data labels, and clean axes.
- **Export:** Saved to [`trips_per_area.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s10_auto_trips/trips_per_area.png).

---

### 4. Task 4: Fare Distribution Histogram with Central Tendency Reference
- **Histogram:** Visualized with 15 discrete bins (`ax.hist(bins=15)`).
- **Statistical Reference:** Highlighted mean fare using a red dashed vertical line (`ax.axvline()`) with dynamic mean annotation in the legend.
- **Artifact Verification:** Verified programmatically with `Path.exists()` that all four PNG charts exist on disk:
  - `daily_fare_line.png` $\rightarrow$ **True**
  - `fare_vs_distance.png` $\rightarrow$ **True**
  - `trips_per_area.png` $\rightarrow$ **True**
  - `fare_hist.png` $\rightarrow$ **True**
- **Export:** Saved to [`fare_hist.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s10_auto_trips/fare_hist.png).

---

## 🚀 Execution & Reproduction

```bash
cd s10_auto_trips
python auto_trips.py
```

Or open `auto_trips.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
