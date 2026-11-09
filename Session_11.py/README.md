# Session 11: Data Visualization: Matplotlib (Part 2)

This folder contains the complete, production-grade implementation for **Session 11 - Data Visualization: Matplotlib (Part 2)** of the Data Science Analysis Portfolio.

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
├── s10_auto_trips/
└── s11_auto_subplots/
    ├── auto_subplots.ipynb     # Main Jupyter Notebook with pre-executed code & multi-panel plots
    ├── auto_subplots.py        # Standalone end-to-end Python script
    ├── auto_trips.csv          # 600-row auto-rickshaw fleet trips dataset
    ├── trip_grid.png           # Task 1: 2x2 multi-panel subplot dashboard
    ├── fare_vs_trips_dual.png  # Task 2: Synchronized dual-axis chart (twinx)
    ├── fare_by_area_box.png    # Task 3: Boxplots per area (no groupby / no seaborn)
    ├── fare_peak_annotated.png # Task 4: Peak day arrow annotation, text callout & mean line
    └── README.md               # Project documentation & visualization guide
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: Multi-Panel Dashboard Layout (2x2 Grid)
- **Data Ingestion:** Loaded `auto_trips.csv` with `parse_dates=['trip_date']`.
- **Subplot Matrix:** Configured using `plt.subplots(2, 2, figsize=(12, 8))`:
  - `axes[0, 0]`: Daily total fare time series (`resample('D')`).
  - `axes[0, 1]`: Distance vs. fare scatter plot.
  - `axes[1, 0]`: Trips per Ahmedabad municipal area bar chart.
  - `axes[1, 1]`: Continuous fare distribution histogram (15 bins).
- **Optimization:** Invoked `plt.tight_layout()` to prevent label overlap.
- **Saved to:** [`trip_grid.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s11_auto_subplots/trip_grid.png).

---

### 2. Task 2: Synchronized Dual-Axis Time Series (`twinx`)
- **Dual-Axis Setup:**
  - **Left Y-Axis (Blue):** Daily total fare as a solid line (`linewidth=2`, `marker='o'`).
  - **Right Y-Axis (Red):** Daily trip volume as a dashed line (`linestyle='--'`, `marker='s'`).
- **Legend Integration (Hint Applied):**
  Joined handles across both axes using `ax1.get_legend_handles_labels()` and `ax2.get_legend_handles_labels()` into a single unified legend.
- **Saved to:** [`fare_vs_trips_dual.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s11_auto_subplots/fare_vs_trips_dual.png).

---

### 3. Task 3: Distribution Boxplots per Area (List Comprehension & `.loc`)
- **Constraint Strictly Honored:** Implemented without `groupby` or Seaborn.
- **List Comprehension Slicing:**
  ```python
  areas = ['Navrangpura', 'Maninagar', 'Satellite', 'Vastrapur', 'Paldi']
  area_fares = [df.loc[df['area'] == a, 'fare_inr'].values for a in areas]
  ```
- **Tick Formatting:** Invoked `ax.set_xticklabels(areas)` after drawing.
- **Saved to:** [`fare_by_area_box.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s11_auto_subplots/fare_by_area_box.png).

---

### 4. Task 4: Peak Revenue Annotation, Callouts & Mean Benchmark
- **Peak Identification:** Computed via `daily_fare_series.idxmax()` (Peak date: `2025-04-28`, Peak fare: `₹4,868`).
- **Assertion:**
  `assert peak_date == daily_fare_series.idxmax()` $\rightarrow$ **PASSED**.
- **Visual Callouts:**
  - `ax.annotate`: Custom black arrow pointing directly to the peak data coordinate.
  - `ax.text`: Highlighted box displaying the exact peak revenue figure.
  - `ax.axhline`: Red dashed horizontal line at the daily average benchmark (₹2,890.37).
- **Verification:** Verified with `Path.exists()` that all four PNG charts exist on disk.
- **Saved to:** [`fare_peak_annotated.png`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s11_auto_subplots/fare_peak_annotated.png).

---

## 🚀 Execution & Reproduction

```bash
cd s11_auto_subplots
python auto_subplots.py
```

Or open `auto_subplots.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
