# Session 6: Data Cleaning (Part 1: Missing Values)

This folder contains the complete, production-grade implementation for **Session 6 - Data Cleaning (Part 1: Missing Values)** of the Data Science Analysis Portfolio.

---

## 📁 Repository Structure

```text
ds_analysis_portfolio/
├── README.md
├── s04_society_collect/
├── s05_fest_collect/
└── s06_bike_cleaning/
    ├── bike_cleaning.ipynb    # Main Jupyter Notebook with complete pre-executed outputs
    ├── bike_cleaning.py       # Standalone end-to-end Python script
    ├── bike_listings_raw.csv  # Task 1: 400-row raw dataset with MCAR, MAR, and MNAR missingness
    ├── bike_listings_s6.csv   # Task 4: Cleaned, imputed dataset with 0 missing values
    └── README.md              # Project documentation & methodology
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: Synthetic Two-Wheeler Listings & Missingness Mechanisms
- **Dataset (Seed: 42):** 400 used two-wheeler listings in Gujarat (`listing_id`, `brand`, `city`, `model_year`, `km_driven`, `owner_count`, `price_inr`).
- **Missingness Mechanisms Induced:**
  - **MCAR (Missing Completely At Random):** Blanked 8% of `km_driven` completely at random (32 missing rows = 8.00%).
  - **MAR (Missing At Random):** Blanked 50% of `owner_count` for vehicles with `model_year < 2013` (67 missing rows = 16.75%).
  - **MNAR (Missing Not At Random):** Blanked top 5% of `price_inr` using `quantile(0.95)` cut-off (20 missing rows = 5.00%).
- **Export:** Saved to [`bike_listings_raw.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s06_bike_cleaning/bike_listings_raw.csv).

---

### 2. Task 2: Missing Data Auditing & Mechanism Profiling
- **Missing Report:**

| column | missing_count | missing_pct | mechanism |
| :--- | :---: | :---: | :---: |
| `listing_id` | 0 | 0.00% | None |
| `brand` | 0 | 0.00% | None |
| `city` | 0 | 0.00% | None |
| `model_year` | 0 | 0.00% | None |
| `km_driven` | 32 | 8.00% | **MCAR** |
| `owner_count` | 67 | 16.75% | **MAR** |
| `price_inr` | 20 | 5.00% | **MNAR** |

- **Complete Rows Count (`notnull()`):** 289 complete cases out of 400 (72.25%).
- **MAR Verification:**
  - `model_year < 2013`: **49.63%** missing in `owner_count`
  - `model_year >= 2013`: **0.00%** missing in `owner_count`
  - *Confirms that missingness in `owner_count` depends directly on an observed covariate (`model_year`).*
- *Constraint:* Generated entirely with native Pandas without external auto-EDA libraries.

---

### 3. Task 3: DropNA Deletion Strategies Evaluation
Comparison of row and column retention and impact on price metric:

| DataFrame | Strategy | Row Count | Column Count | Mean Price (INR) |
| :--- | :--- | :---: | :---: | :---: |
| **Raw Data** | Baseline (all non-missing) | 400 | 7 | ₹79,096.46 |
| **`drop_any`** | `dropna(how='any')` | 289 | 7 | ₹80,949.54 |
| **`drop_thresh`** | `dropna(thresh=6)` | 392 | 7 | ₹79,090.14 |

- **Column Deletion (`drop_cols` with `axis=1, thresh=360`):**
  - Retained: `['listing_id', 'brand', 'city', 'model_year', 'km_driven', 'price_inr']`
  - Dropped: `owner_count` (had only 333 non-null values, failing the 360 non-null threshold).

---

### 4. Task 4: Imputation & Quality Validation
- **Imputation Strategy:**
  - `km_driven`: Imputed with `median()` (robust against mileage outliers).
  - `owner_count`: Imputed with `mode()[0]` (most frequent discrete owner tier).
  - `price_inr`: Sorted by `model_year`, forward-filled (`ffill()`), and backward-filled (`bfill()`) for boundary cases.
- **Mean Price Comparison:**
  - Raw Non-Missing: **₹79,096.46**
  - `drop_any`: **₹80,949.54**
  - `bikes_filled`: **₹78,436.87**
- **Validation:** Confirmed **0 missing values** (`bikes_filled.isna().sum().sum() == 0`).
- **Export:** Saved to [`bike_listings_s6.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s06_bike_cleaning/bike_listings_s6.csv).

---

## 🚀 Execution & Reproduction

```bash
cd s06_bike_cleaning
python bike_cleaning.py
```

Or open `bike_cleaning.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
