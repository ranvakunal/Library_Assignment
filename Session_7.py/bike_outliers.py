"""
SESSION 7 - Data Cleaning (Part 2: Outliers & Data Types)
Used Two-Wheeler Outlier Auditing, Treatment & Data Type Engineering

Repository: ds_analysis_portfolio
Subfolder / Branch: s07_bike_outliers
"""

import os
import numpy as np
import pandas as pd

def main():
    print("=" * 70)
    print("SESSION 7: DATA CLEANING (PART 2: OUTLIERS & DATA TYPES)")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: Load Data, Inject Outliers & Detect (IQR vs Z-Score)
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Loading 'bike_listings_s6.csv' and injecting outliers (Seed=7)...")
    df = pd.read_csv('bike_listings_s6.csv')

    np.random.seed(7)
    
    price_idx = np.random.choice(df.index, size=10, replace=False)
    df.loc[price_idx, 'price_inr'] = df.loc[price_idx, 'price_inr'] * 6

 
    km_idx = np.random.choice(df.index, size=6, replace=False)
    df.loc[km_idx, 'km_driven'] = 400000.0

    
    def get_iqr_outliers(series):
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        return (series < lower) | (series > upper)

    def get_zscore_outliers(series, thresh=3):
        z = (series - series.mean()) / series.std()
        return z.abs() > thresh

    p_iqr = get_iqr_outliers(df['price_inr']).sum()
    p_z = get_zscore_outliers(df['price_inr']).sum()
    k_iqr = get_iqr_outliers(df['km_driven']).sum()
    k_z = get_zscore_outliers(df['km_driven']).sum()

    print(f"price_inr : IQR flagged = {p_iqr} | Z-Score (>3) flagged = {p_z}")
    print(f"km_driven : IQR flagged = {k_iqr} | Z-Score (>3) flagged = {k_z}")

    # -------------------------------------------------------------------------
    # Task 2: Treat Outliers (clip with IQR, 5th-95th percentile, log1p)
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Treating Outliers (Capping, Winsorizing, Log Transform)...")
   
    q1 = df['price_inr'].quantile(0.25)
    q3 = df['price_inr'].quantile(0.75)
    iqr = q3 - q1
    df['price_capped'] = df['price_inr'].clip(lower=q1 - 1.5 * iqr, upper=q3 + 1.5 * iqr)

    
    df['price_wins'] = df['price_inr'].clip(lower=df['price_inr'].quantile(0.05), upper=df['price_inr'].quantile(0.95))

   
    df['km_log'] = np.log1p(df['km_driven'])

    treatment_table = pd.DataFrame([
        {'Column': 'price_inr (original)', 'Max': df['price_inr'].max(), 'Mean': df['price_inr'].mean()},
        {'Column': 'price_capped (IQR)', 'Max': df['price_capped'].max(), 'Mean': df['price_capped'].mean()},
        {'Column': 'price_wins (5th-95th)', 'Max': df['price_wins'].max(), 'Mean': df['price_wins'].mean()},
        {'Column': 'km_driven (original)', 'Max': df['km_driven'].max(), 'Mean': df['km_driven'].mean()},
        {'Column': 'km_log (log1p)', 'Max': df['km_log'].max(), 'Mean': df['km_log'].mean()}
    ])
    print("\nOutlier Treatment Impact Table:")
    print(treatment_table.to_string(index=False))

    # -------------------------------------------------------------------------
    # Task 3: Data Type Optimization & Deep Memory Profiling
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Data Type Conversions & Deep Memory Profiling...")
    bikes_typed = df.copy()
    mem_before = bikes_typed.memory_usage(deep=True).sum()

   
    bikes_typed['price_inr'] = bikes_typed['price_inr'].apply(lambda val: f"Rs {int(round(val)):,}")
   
    bikes_typed['price_inr'] = bikes_typed['price_inr'].str.replace('Rs ', '', regex=False).str.replace(',', '', regex=False)
    bikes_typed['price_inr'] = pd.to_numeric(bikes_typed['price_inr'], errors='coerce')

   
    bikes_typed['brand'] = bikes_typed['brand'].astype('category')
    bikes_typed['city'] = bikes_typed['city'].astype('category')
    bikes_typed['owner_count'] = bikes_typed['owner_count'].astype('int8')
    bikes_typed['is_first_owner'] = bikes_typed['owner_count'] == 1

    mem_after = bikes_typed.memory_usage(deep=True).sum()
    savings_pct = ((mem_before - mem_after) / mem_before) * 100
    print(f"Memory Before: {mem_before:,} bytes | Memory After: {mem_after:,} bytes")
    print(f"Memory Savings: {savings_pct:.2f}%")

    # -------------------------------------------------------------------------
    # Task 4: Multi-Format Date Parsing & Temporal Feature Engineering
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Multi-Format Date Parsing & Feature Engineering...")
    np.random.seed(7)
    dates_2024 = pd.date_range('2024-01-01', '2024-12-31')
    sampled = pd.Series(np.random.choice(dates_2024, size=len(bikes_typed)))

    mask = np.random.rand(len(bikes_typed)) < 0.60
    date_strings = []
    for d, is_ddmmyyyy in zip(sampled, mask):
        if is_ddmmyyyy:
            date_strings.append(d.strftime('%d/%m/%Y'))
        else:
            date_strings.append(d.strftime('%d-%b-%Y'))

    bikes_typed['listed_on'] = date_strings

    
    p1 = pd.to_datetime(bikes_typed['listed_on'], format='%d/%m/%Y', errors='coerce')
    p2 = pd.to_datetime(bikes_typed['listed_on'], format='%d-%b-%Y', errors='coerce')
    bikes_typed['listed_on'] = p1.fillna(p2)

    nat_count = int(bikes_typed['listed_on'].isna().sum())
    assert nat_count == 0, f"Found {nat_count} NaT values!"
    print(f"Zero NaT confirmed ({nat_count} NaT remaining).")

    bikes_typed['listed_month'] = bikes_typed['listed_on'].dt.month
    bikes_typed.to_csv('bike_listings_s7.csv', index=False)
    print(f"Saved 'bike_listings_s7.csv' with shape: {bikes_typed.shape}")
    print("\nSession 7 pipeline completed successfully!")

if __name__ == '__main__':
    main()
