#===================================================================
"""
SESSION 4 - Data Collection using Pandas (Part 1)
Housing Society Electricity Consumption & Ingestion Pipeline

"""
#====================================================================
import os
import itertools
import numpy as np
import pandas as pd
import openpyxl

def main():
    print("=" * 70)
    print("SESSION 4: DATA COLLECTION USING PANDAS (PART 1)")
    print("=" * 70)
    
    # -------------------------------------------------------------------------
    # Task 2: Generate 1,200 Monthly Readings & Export to 5 Formats
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Generating 1,200 Electricity Readings (Seed=42)...")
    np.random.seed(42)

    towers = ['A', 'B', 'C', 'D']
    flat_ids = [f"{t}-{i:02d}" for t in towers for i in range(1, 26)]
    months = [f"2025-{m:02d}" for m in range(1, 13)]

    records = list(itertools.product(flat_ids, months))
    flats_col = [r[0] for r in records]
    months_col = [r[1] for r in records]

    
    units_kwh = np.random.randint(60, 421, size=len(records))
    amount_inr = units_kwh * 7.5
    paid = np.random.choice(['Yes', 'No'], size=len(records), p=[0.9, 0.1])

    df_readings = pd.DataFrame({
        'flat_id': flats_col,
        'month': months_col,
        'units_kwh': units_kwh,
        'amount_inr': amount_inr,
        'paid': paid
    })

    print(f"Generated DataFrame shape: {df_readings.shape}")
    print(f"Total units_kwh sum: {df_readings['units_kwh'].sum():,}")

    
    df_readings.to_csv('readings_comma.csv', index=False)
    df_readings.to_csv('readings_semicolon.csv', sep=';', index=False)
    df_readings.to_csv('readings_tab.tsv', sep='\t', index=False)
    df_readings.to_excel('readings.xlsx', index=False)
    df_readings.to_json('readings.json', orient='records', indent=2)
    print("Saved: readings_comma.csv, readings_semicolon.csv, readings_tab.tsv, readings.xlsx, readings.json")

    # -------------------------------------------------------------------------
    # Task 3: Load All 5 Formats & Verify Ingestion Integrity
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Loading All 5 Formats & Verifying Integrity...")
    dfs = {
        'readings_comma.csv': pd.read_csv('readings_comma.csv'),
        'readings_semicolon.csv': pd.read_csv('readings_semicolon.csv', sep=';'),
        'readings_tab.tsv': pd.read_csv('readings_tab.tsv', sep='\t'),
        'readings.xlsx': pd.read_excel('readings.xlsx'),
        'readings.json': pd.read_json('readings.json')
    }

    summary_rows = []
    for fname, df_item in dfs.items():
        summary_rows.append({
            'File Name': fname,
            'Shape': str(df_item.shape),
            'units_kwh Sum': int(df_item['units_kwh'].sum())
        })

    summary_df = pd.DataFrame(summary_rows)
    print("\nIngestion Summary Table:")
    print(summary_df.to_string(index=False))

    all_shapes_match = len(set(summary_df['Shape'])) == 1
    all_sums_match = len(set(summary_df['units_kwh Sum'])) == 1
    all_match = all_shapes_match and all_sums_match
    print(f"\nAll five files match: {all_match}")

    # -------------------------------------------------------------------------
    # Task 1: Create Messy Dataset & Build Issue Report
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Inducing Data Quality Issues & Auditing (Detection Only)...")
    np.random.seed(42)
    df_messy = df_readings.copy()

    
    num_blank = int(0.05 * len(df_messy))
    blank_indices = np.random.choice(df_messy.index, size=num_blank, replace=False)
    df_messy.loc[blank_indices, 'units_kwh'] = np.nan


    df_messy['amount_inr'] = df_messy['amount_inr'].apply(lambda val: f"Rs {val:.2f}")


    yes_variants = ['yes', 'YES', 'Yes']
    no_variants = ['No', 'no', 'NO']
    df_messy['paid'] = df_messy['paid'].apply(
        lambda val: np.random.choice(yes_variants) if val == 'Yes' else np.random.choice(no_variants)
    )

    df_messy.to_csv('readings_messy.csv', index=False)
    print("Saved messy dataset to 'readings_messy.csv'")

    
    df_loaded_messy = pd.read_csv('readings_messy.csv')

    print("\n--- df.info() ---")
    df_loaded_messy.info()

    print("\n--- df.describe(include='all') ---")
    print(df_loaded_messy.describe(include='all'))

    issue_report = pd.DataFrame({
        'column_name': df_loaded_messy.columns,
        'dtype': [str(df_loaded_messy[col].dtype) for col in df_loaded_messy.columns],
        'missing_count': [int(df_loaded_messy[col].isnull().sum()) for col in df_loaded_messy.columns],
        'unique_count': [int(df_loaded_messy[col].nunique()) for col in df_loaded_messy.columns]
    })
    issue_report.to_csv('society_issue_report.csv', index=False)

    print("\n--- society_issue_report.csv ---")
    print(issue_report.to_string(index=False))

    # -------------------------------------------------------------------------
    # Task 4: High-Volume Meter Data Chunking (meter_big.csv, 60,000 rows)
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Scalable Meter Data Processing with Chunks (60,000 rows)...")
    np.random.seed(42)
    n_rows = 60000

    big_flats = np.random.choice(flat_ids, size=n_rows)
    big_hours = np.random.randint(1, 25, size=n_rows)
    big_kwh = np.round(np.random.uniform(0.1, 2.5, size=n_rows), 2)

    df_big = pd.DataFrame({
        'flat_id': big_flats,
        'hour_no': big_hours,
        'kwh': big_kwh
    })
    df_big.to_csv('meter_big.csv', index=False)

    gen_rows = len(df_big)
    gen_kwh = df_big['kwh'].sum()

    print(f"Generated 'meter_big.csv': {gen_rows:,} rows")
    print(f"Generating DataFrame Total kWh: {gen_kwh:,.2f}")

    
    chunk_count = 0
    total_chunk_rows = 0
    total_chunk_kwh = 0.0

    for chunk in pd.read_csv('meter_big.csv', chunksize=10000):
        chunk_count += 1
        total_chunk_rows += len(chunk)
        total_chunk_kwh += chunk['kwh'].sum()

    diff_kwh = abs(gen_kwh - total_chunk_kwh)
    chunks_match = (chunk_count == 6)
    rows_match = (gen_rows == total_chunk_rows)
    kwh_match = (diff_kwh <= 0.01)

    print(f"\nChunk count: {chunk_count}")
    print(f"Total rows - Generating: {gen_rows:,} | Chunks: {total_chunk_rows:,} | Match: {rows_match}")
    print(f"Total kWh  - Generating: {gen_kwh:.2f} | Chunks: {total_chunk_kwh:.2f} | Difference: {diff_kwh:.4f}")
    print(f"Match within 0.01: {kwh_match}")

    assert chunks_match, f"Expected 6 chunks, got {chunk_count}"
    assert rows_match, "Row counts do not match!"
    assert kwh_match, f"Difference {diff_kwh} exceeds 0.01 tolerance!"
    print("\nAll validations passed successfully!")

if __name__ == '__main__':
    main()
