# Session 5: Data Collection using Pandas (Part 2)

This folder contains the complete, production-grade implementation for **Session 5 - Data Collection using Pandas (Part 2)** of the Data Science Analysis Portfolio.

---

## 📁 Repository Structure

```text
ds_analysis_portfolio/
├── README.md
├── s04_society_collect/
└── s05_fest_collect/
    ├── fest_collect.ipynb      # Main Jupyter Notebook with complete pre-executed outputs
    ├── fest_collect.py         # Standalone end-to-end Python script
    ├── fest.db                 # Task 1: SQLite database containing 'registrations' table
    ├── sponsors_api.json       # Task 2: 15-sponsor nested API-style JSON payload
    ├── fest_events.csv         # Task 3: 5-row event schedule and venue dataset
    ├── fest_data/              # Task 4: Multi-file partition folder
    │   ├── day1.csv            # 130 rows
    │   ├── day2.csv            # 140 rows
    │   └── day3.csv            # 130 rows
    ├── fest_master.csv         # Task 4: Merged master dataset (400 rows, 0 missing venues)
    └── README.md               # Project documentation & execution guide
```

---

## 🎯 Task Summaries & Validation

### 1. Task 1: Relational SQLite Storage & SQL Extraction
- **Database:** `fest.db` connected via `sqlite3.connect`.
- **Table:** `registrations` written with `to_sql(index=False, if_exists='replace')`.
- **Dataset Generation (Seed: 42):**
  - `reg_id`: `R001` to `R400`
  - `student_id`: `S001` to `S400`
  - `event`: 5 categories (`Dance`, `Coding`, `Quiz`, `Gaming`, `Music`)
  - `college`: 6 distinct institutions
  - `ticket_inr`: 0 to 500 in steps of 50 (`[0, 50, ..., 500]`)
  - `paid`: "Yes" / "No"
- **SQL Ingestion (Constraint: Simple `SELECT ... WHERE`):**
  ```python
  query = "SELECT * FROM registrations WHERE paid = 'Yes'"
  df_paid_query = pd.read_sql_query(query, con)
  df_paid_sql = pd.read_sql(query, con)
  ```
- **Validation:** Both shapes match: `(210, 6)`.

### 2. Task 2: Nested API JSON Response & Normalization
- **Payload (`sponsors_api.json`):** Nested structure containing 15 fictional sponsors:
  ```json
  {
    "status": "ok",
    "data": [
      {
        "sponsor": "TechGlobal Systems",
        "amount_inr": 250000,
        "contact": {
          "city": "Bengaluru",
          "tier": "Title"
        }
      }
    ]
  }
  ```
- **Flattening:** Ingested with `json.load()` and flattened using `pd.json_normalize(loaded_api['data'])`.
- **Validated Columns:**
  - `sponsor`
  - `amount_inr`
  - `contact.city`
  - `contact.tier`

### 3. Task 3: Remote Data Ingestion (GitHub Raw URL)
- **Dataset (`fest_events.csv`):** 5 events matching the registration event categories:
  - `Dance` $\rightarrow$ Main Auditorium (Day 1)
  - `Coding` $\rightarrow$ Tech Lab 1 (Day 1)
  - `Quiz` $\rightarrow$ Seminar Hall (Day 2)
  - `Gaming` $\rightarrow$ Gaming Lounge (Day 2)
  - `Music` $\rightarrow$ Open Amphitheatre (Day 3)
- **Ingestion:** Loaded with `pd.read_csv()` using its raw URL (`raw.githubusercontent.com`).
- **Validation:** `events.shape == (5, 4)`.

### 4. Task 4: File Splitting, Batch Globbing, Concat & Relational Merge
- **Folder Creation:** `Path('fest_data').mkdir(exist_ok=True)`
- **Partitioning:**
  - `day1.csv`: 130 rows
  - `day2.csv`: 140 rows
  - `day3.csv`: 130 rows
- **Batch Loading:**
  ```python
  csv_paths = sorted(Path('fest_data').glob('day*.csv'))
  df_concat = pd.concat([pd.read_csv(f) for f in csv_paths], ignore_index=True)
  ```
- **Relational Merge:**
  ```python
  df_master = df_concat.merge(events, on='event', how='left', validate='m:1')
  df_master.to_csv('fest_master.csv', index=False)
  ```
- **Assertions Passed:**
  - `assert len(df_master) == 400`
  - `assert df_master['venue'].isnull().sum() == 0`

---

## 🚀 Execution & Reproduction

```bash
cd s05_fest_collect
python fest_collect.py
```

Or open `fest_collect.ipynb` in VS Code / Jupyter Lab and select **Kernel > Restart & Run All**.
