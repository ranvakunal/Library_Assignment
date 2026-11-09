# Session 8: Data Cleaning (Part 3: Duplicates, Typos, Consistency)

This folder contains the complete, production-grade implementation for **Session 8 - Data Cleaning (Part 3: Duplicates, Typos, Consistency)** of the Data Science Analysis Portfolio.

---

## 📁 Repository Structure

```text
ds_analysis_portfolio/
├── README.md
├── s04_society_collect/
├── s05_fest_collect/
├── s06_bike_cleaning/
├── s07_bike_outliers/
└── s08_bike_duplicates/
    ├── bike_duplicates.ipynb    # Main Jupyter Notebook with complete pre-executed outputs
    ├── bike_duplicates.py       # Standalone end-to-end Python script
    ├── bike_listings_s7.csv     # Input dataset loaded from Session 7
    ├── bike_listings_clean.csv  # Task 4: Final deduplicated, standardized & unified dataset
    └── README.md                # Project documentation & methodology
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: Duplicate Injection & Multi-Level Auditing
- **Setup:** Loaded `bike_listings_s7.csv` (400 rows).
- **Injected Noise:**
  - Added **25 exact copies** of random rows using `.sample(25, random_state=42)`.
  - Added **10 relisted rows** with identical `listing_id` but with `price_inr` discounted by 5%.
  - Total combined rows: **435 rows**.
- **Audit Findings:**
  - Exact duplicate rows count via `df.duplicated()`: **25**.
  - Total rows sharing a `listing_id` via `df.duplicated(subset='listing_id', keep=False)`: **70 rows**.

---

### 2. Task 2: Sequential Deduplication Pipeline
- **Step 1 (Exact Deduplication):**
  - Applied `drop_duplicates()` $\rightarrow$ removed 25 exact duplicate rows.
  - Result: `bikes_nodup` has **410 rows**.
- **Step 2 (Business Logic Deduplication):**
  - Retained latest relisted row (new price) using `drop_duplicates(subset='listing_id', keep='last')`.
  - Result: `bikes_unique` has **400 rows**.
- **Assertions Passed:**
  - `assert len(bikes_unique) == 400`
  - `assert bikes_unique['listing_id'].nunique() == 400`

---

### 3. Task 3: Text Normalization & Fuzzy Typo Resolution
- **Inconsistencies Induced:**
  - Lowercase `brand` and `city` on 30 random rows.
  - Added trailing whitespace to 20 rows.
  - Misspelled `Veloce` as `'Velose'` and `Ahmedabad` as `'Ahmdabad'` on 12 rows each.
  - Resulted in **13 noisy unique variants** for both `brand` and `city`.
- **Repair Pipeline:**
  1. Whitespace stripped: `.str.strip()`
  2. Capitalization standardized: `.str.title()`
  3. Fuzzy matching: `difflib.get_close_matches(cutoff=0.8)` mapped:
     - `'Velose'` $\rightarrow$ `'Veloce'`
     - `'Ahmdabad'` $\rightarrow$ `'Ahmedabad'`
- **Validation:** Both `brand` and `city` strictly restored to **exactly 4 canonical categories**.

---

### 4. Task 4: Boolean Encoding & Final Schema Audit
- **Messy Insurance Feature:** Added `is_insured` with real-world variants:
  `['Yes', 'yes', 'Y', 'NO', 'no', 'N', ' yes ']`
- **Unification Pipeline:**
  ```python
  cleaned = df['is_insured'].astype(str).str.strip().str.lower()
  df['is_insured'] = cleaned.map({'yes': 1, 'y': 1, 'no': 0, 'n': 0}).astype(int)
  ```
- **Integrity Checks:**
  - Confirmed **400 unique listing_ids**.
  - Confirmed **4 unique brands** (`Tarang`, `Sundar`, `Veloce`, `Rajhans`).
  - Confirmed **4 unique cities** (`Rajkot`, `Ahmedabad`, `Surat`, `Vadodara`).
  - Confirmed binary boolean values $\{0, 1\}$ in `is_insured`.
- **Saved to:** [`bike_listings_clean.csv`](file:///C:/Users/Lenovo/.gemini/antigravity/scratch/ds_analysis_portfolio/s08_bike_duplicates/bike_listings_clean.csv)

---

## 🚀 Execution & Reproduction

```bash
cd s08_bike_duplicates
python bike_duplicates.py
```

Or open `bike_duplicates.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
