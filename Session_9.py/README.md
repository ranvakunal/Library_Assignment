# Session 9: Working with Date & Time Data

This folder contains the complete, production-grade implementation for **Session 9 - Working with Date & Time Data** of the Data Science Analysis Portfolio.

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
└── s09_upi_dates/
    ├── upi_dates.ipynb        # Main Jupyter Notebook with complete pre-executed outputs
    ├── upi_dates.py           # Standalone end-to-end Python reproduction script
    ├── upi_raw.csv            # Task 1: Raw 3,000 UPI transactions with string dates
    ├── upi_daily.csv          # Task 3: Daily resampled totals ('D')
    ├── upi_weekly.csv         # Task 3: Weekly resampled totals ('W')
    ├── upi_monthly.csv        # Task 3: Monthly resampled totals ('ME')
    ├── upi_clean.csv          # Task 4: Clean dataset with IST timestamps & engineered features
    └── README.md              # Project documentation & methodology
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: UPI Transaction Synthesis & Datetime Ingestion
- **Generation (Seed: 42):** 3,000 transactions between `01/01/2025` and `30/06/2025`.
- **String Construction (Hint Applied):**
  ```python
  start_date = pd.to_datetime('2025-01-01 00:00:00')
  txn_times = pd.Series(start_date + pd.to_timedelta(minutes_offset, unit='m'))
  txn_time_str = txn_times.dt.strftime('%d/%m/%Y %H:%M')
  ```
- **Parsing:** Saved to `upi_raw.csv`, reloaded, and parsed with explicit format `format='%d/%m/%Y %H:%M'`.
- **Validation:** Converted `txn_time` to native `datetime64[us]`.

---

### 2. Task 2: Component Extraction & Time Feature Engineering
- **Extracted Temporal Features:**
  - `year`, `month`, `day`, `weekday` (`.dt.day_name()`), `quarter`, `hour`
  - `is_weekend` (`.dt.day_of_week.isin([5, 6])`)
  - `is_month_end` (`.dt.is_month_end`)
- **Discretization with `.loc` Masks (Constraint: No `pd.cut`):**
  - **Morning:** 05:00 to 11:59 $\rightarrow$ **869 transactions**
  - **Afternoon:** 12:00 to 16:59 $\rightarrow$ **635 transactions**
  - **Evening:** 17:00 to 21:59 $\rightarrow$ **621 transactions**
  - **Night:** 22:00 to 04:59 $\rightarrow$ **875 transactions**

---

### 3. Task 3: Time Series Resampling & Aggregation Invariance
- **Datetime Indexing:** Sorted index on `txn_time`.
- **Resampling Frequencies:**
  - `daily_total` (`'D'`): 181 periods
  - `weekly_total` (`'W'`): 27 periods
  - `monthly_total` (`'ME'`): 6 periods
- **Assertion:** Verified aggregation invariance across time scales:
  $$\text{Raw Sum} = \text{Daily Sum} = \text{Weekly Sum} = \text{Monthly Sum} = ₹7,600,666.00$$
- **Exports:** Saved [`upi_daily.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s09_upi_dates/upi_daily.csv), [`upi_weekly.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s09_upi_dates/upi_weekly.csv), and [`upi_monthly.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s09_upi_dates/upi_monthly.csv).

---

### 4. Task 4: Timezone Localization, Conversion & Peak Hour Shift
- **Timezone Engineering:**
  ```python
  df['txn_time_utc'] = df['txn_time'].dt.tz_localize('UTC')
  df['txn_time_ist'] = df['txn_time_utc'].dt.tz_convert('Asia/Kolkata')
  ```
- **Offset Verification:**
  - First Row UTC: `2025-03-26 16:38:00+00:00`
  - First Row IST: `2025-03-26 22:08:00+05:30`
  - Verified exact $+05:30$ shift.
- **Busiest Hour Analysis:**
  - UTC Server Peak: **01:00** (169 transactions)
  - IST Local Peak: **20:00** (151 transactions)
- **Saved to:** [`upi_clean.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s09_upi_dates/upi_clean.csv).

---

## 🚀 Execution & Reproduction

```bash
cd s09_upi_dates
python upi_dates.py
```

Or open `upi_dates.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
