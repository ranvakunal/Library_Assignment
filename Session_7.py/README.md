# Session 7: Data Cleaning (Part 2: Outliers & Data Types)

This folder contains the complete, production-grade implementation for **Session 7 - Data Cleaning (Part 2: Outliers & Data Types)** of the Data Science Analysis Portfolio.

---

## 📁 Repository Structure

```text
ds_analysis_portfolio/
├── README.md
├── s04_society_collect/
├── s05_fest_collect/
├── s06_bike_cleaning/
└── s07_bike_outliers/
    ├── bike_outliers.ipynb    # Main Jupyter Notebook with complete pre-executed outputs & boxplot
    ├── bike_outliers.py       # Standalone end-to-end Python script
    ├── bike_listings_s6.csv   # Input dataset loaded from Session 6
    ├── bike_listings_s7.csv   # Task 4: Cleaned dataset with treated outliers, optimized types & dates
    └── README.md              # Project documentation & methodology
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: Outlier Injection & Multi-Method Detection
- **Dataset Setup (Seed: 7):**
  - Loaded `bike_listings_s6.csv` (400 listings).
  - Multiplied 10 random `price_inr` values by 6.
  - Set 6 random `km_driven` values to 400,000.
- **Detection Auditing (Constraint: No SciPy; use native `mean()` and `std()`):**

| Feature | IQR Fences ($1.5 \times \text{IQR}$) | IQR Flagged | Z-Score Flagged ($|Z| > 3$) |
| :--- | :---: | :---: | :---: |
| `price_inr` | `[-35,463.8, 186,901.2]` | **10** | **8** |
| `km_driven` | `[-21,750.0, 116,250.0]` | **6** | **6** |

- Visualized with Pandas `boxplot` for both continuous variables.

---

### 2. Task 2: Outlier Treatment Benchmarking
- **Treatment Strategies (Constraint: Do not drop rows; do not use SciPy's `winsorize`):**
  - `price_capped`: Clipped at IQR upper fence (186,901.25) using `clip()`.
  - `price_wins`: Winsorized by clipping at 5th and 95th percentiles using `quantile()`.
  - `km_log`: Skewness compression via `np.log1p()`.
- **Treatment Impact Table:**

| Column Name | Treatment Technique | Max Value | Mean Value |
| :--- | :--- | :---: | :---: |
| `price_inr` | Original (Injected Outliers) | ₹794,610.00 | ₹89,100.79 |
| `price_capped` | IQR Capping & Flooring | ₹186,901.25 | ₹80,976.62 |
| `price_wins` | 5th-95th Percentile Winsorization | ₹130,903.00 | ₹79,640.46 |
| `km_driven` | Original (Injected Outliers) | 400,000.00 | 50,966.66 |
| `km_log` | `np.log1p` Transformation | 12.90 | 10.49 |

---

### 3. Task 3: Data Type Conversions & Deep Memory Optimization
- **String Cleaning:** Rewrote `price_inr` as currency text `'Rs 45,000'`, then cleanly parsed back to numeric with `str.replace()` and `pd.to_numeric(errors='coerce')`.
- **Type Downcasting:**
  - `brand` & `city` $\rightarrow$ `category`
  - `owner_count` $\rightarrow$ `int8`
  - `is_first_owner` $\rightarrow$ `bool` (`owner_count == 1`)
- **Memory Footprint Reduction (`memory_usage(deep=True)`):**
  - **Memory Before:** 88,195 bytes
  - **Memory After:** 42,577 bytes
  - **Memory Reduction:** **51.72%** savings!

---

### 4. Task 4: Multi-Format Date Parsing & Temporal Feature Extraction
- **Synthesized Dates (Seed: 7):** Random 2024 dates with 60% formatted as `'DD/MM/YYYY'` and 40% as `'DD-Mon-YYYY'` (e.g. `05-Mar-2024`).
- **Parsing Strategy (Hint Applied):**
  ```python
  p1 = pd.to_datetime(bikes_typed['listed_on'], format='%d/%m/%Y', errors='coerce')
  p2 = pd.to_datetime(bikes_typed['listed_on'], format='%d-%b-%Y', errors='coerce')
  bikes_typed['listed_on'] = p1.fillna(p2)
  ```
- **Validation:** Confirmed **0 `NaT`** values.
- **Engineered Feature:** `listed_month` (`.dt.month`).
- **Export:** Saved final cleaned dataset to [`bike_listings_s7.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s07_bike_outliers/bike_listings_s7.csv).

---

## 🚀 Execution & Reproduction

```bash
cd s07_bike_outliers
python bike_outliers.py
```

Or open `bike_outliers.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
