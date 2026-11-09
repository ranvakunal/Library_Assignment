# Session 4: Data Collection using Pandas (Part 1)

This folder contains the complete, production-grade implementation for **Session 4 - Data Collection using Pandas (Part 1)** of the Data Science Analysis Portfolio.

---

## 📁 Repository Structure

```text
ds_analysis_portfolio/
└── s04_society_collect/
    ├── society_collect.ipynb      # Main Jupyter Notebook with code, markdown & executed outputs
    ├── society_collect.py         # Complete standalone Python execution script
    ├── society_issue_report.csv   # Task 1: Column-level data quality issue report
    ├── readings_messy.csv         # Task 1: Perturbed electricity readings (5% missing, text amounts, mixed case)
    ├── readings_comma.csv         # Task 2: Clean 1,200 readings (standard comma CSV)
    ├── readings_semicolon.csv     # Task 2: Clean 1,200 readings (semicolon delimited)
    ├── readings_tab.tsv           # Task 2: Clean 1,200 readings (tab delimited TSV)
    ├── readings.xlsx              # Task 2: Clean 1,200 readings (Excel workbook via openpyxl)
    ├── readings.json              # Task 2: Clean 1,200 readings (JSON records orientation)
    ├── meter_big.csv              # Task 4: High-volume 60,000 hourly meter readings dataset
    └── README.md                  # Project documentation & execution guide
```

---

## 🎯 Task Summaries & Validation

### 1. Task 2: Synthetic Electricity Readings & Multi-Format Export
- **Random Seed:** `np.random.seed(42)`
- **Flats:** Towers A through D, flats 01 to 25 (`A-01` to `D-25` = 100 flats).
- **Months:** `2025-01` to `2025-12` (12 calendar months).
- **Total Records:** $100 \times 12 = 1,200$ rows.
- **Consumption (`units_kwh`):** Integer range between 60 and 420 kWh.
- **Billing Amount (`amount_inr`):** $\text{units\_kwh} \times 7.5$.
- **Payment Status (`paid`):** Weighted probability: 90% "Yes", 10% "No".
- **Storage Formats Exported:**
  - `readings_comma.csv`
  - `readings_semicolon.csv` (`sep=';'`)
  - `readings_tab.tsv` (`sep='\t'`)
  - `readings.xlsx`
  - `readings.json` (`orient='records'`)

### 2. Task 3: Ingestion & Integrity Verification
- Ingested back all 5 files using:
  - `pd.read_csv('readings_comma.csv')`
  - `pd.read_csv('readings_semicolon.csv', sep=';')`
  - `pd.read_csv('readings_tab.tsv', sep='\t')`
  - `pd.read_excel('readings.xlsx')` (powered by `openpyxl`)
  - `pd.read_json('readings.json')`
- **Verification Results:**
  - `readings_comma.csv`: Shape `(1200, 5)`, `units_kwh` Sum = 289,085
  - `readings_semicolon.csv`: Shape `(1200, 5)`, `units_kwh` Sum = 289,085
  - `readings_tab.tsv`: Shape `(1200, 5)`, `units_kwh` Sum = 289,085
  - `readings.xlsx`: Shape `(1200, 5)`, `units_kwh` Sum = 289,085
  - `readings.json`: Shape `(1200, 5)`, `units_kwh` Sum = 289,085
  - **Match Status:** `All five files match: True`

### 3. Task 1: Messy Dataset Creation & Quality Issue Auditing
- **Noise Induced:**
  - Blanked **5%** of `units_kwh` (60 values set to NaN).
  - Formatted `amount_inr` as currency strings (`'Rs 1234.50'`).
  - Mixed case variations of `paid` (`yes`, `YES`, `No`, `no`, etc.).
- **Exploratory Quality Checks:**
  - `df.info()`: Identified 60 nulls in `units_kwh` and object dtype on `amount_inr` and `paid`.
  - `df.describe(include='all')`: Highlighted 6 unique values in `paid`.
- **Generated Report (`society_issue_report.csv`):**

| column_name | dtype | missing_count | unique_count |
| :--- | :--- | :--- | :--- |
| `flat_id` | str | 0 | 100 |
| `month` | str | 0 | 12 |
| `units_kwh` | float64 | 60 | 339 |
| `amount_inr` | str | 0 | 344 |
| `paid` | str | 0 | 6 |

- *Constraint Honored:* Problems are strictly detected and logged without modifying the dataset.

### 4. Task 4: Scalable Big Data Processing (`chunksize=10000`)
- **Generated Dataset:** `meter_big.csv` (60,000 rows, 3 columns: `flat_id`, `hour_no`, `kwh`).
- **Processing Technique:** Iterated through generator chunks using `pd.read_csv('meter_big.csv', chunksize=10000)`.
- **Validation:**
  - Total chunks iterated: **6**
  - Total rows accumulated: **60,000** (Exact match)
  - Total kWh accumulated: **77,899.05** vs Reference **77,899.05**
  - Difference: **0.0000** ($\le 0.01$ tolerance passed)

---

## 🚀 Execution & Reproduction

To reproduce all outputs from scratch:

```bash
cd s04_society_collect
python society_collect.py
```

Or open `society_collect.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
