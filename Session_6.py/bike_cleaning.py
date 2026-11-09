"""
SESSION 6 - Data Cleaning (Part 1: Missing Values)
Used Two-Wheeler Marketplace Missingness Profiling & Imputation Pipeline

Repository: ds_analysis_portfolio
Subfolder / Branch: s06_bike_cleaning
"""

import os
import numpy as np
import pandas as pd

def main():
    print("=" * 70)
    print("SESSION 6: DATA CLEANING (PART 1: MISSING VALUES)")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: Generate 400 Used Bike Listings & Introduce Missingness
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Generating 400 listings and inducing missingness (Seed=42)...")
    np.random.seed(42)
    n_rows = 400

    listing_ids = [f"L{i:03d}" for i in range(1, n_rows + 1)]
    brands = ['Veloce', 'Rajhans', 'Sundar', 'Tarang']
    cities = ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot']

    df_raw = pd.DataFrame({
        'listing_id': listing_ids,
        'brand': np.random.choice(brands, size=n_rows),
        'city': np.random.choice(cities, size=n_rows),
        'model_year': np.random.randint(2008, 2024, size=n_rows),
        'km_driven': np.random.randint(2000, 90001, size=n_rows).astype(float),
        'owner_count': np.random.randint(1, 4, size=n_rows).astype(float),
        'price_inr': np.random.randint(25000, 140001, size=n_rows).astype(float)
    })

    
    km_blank_count = int(0.08 * n_rows)  
    km_blank_indices = np.random.choice(df_raw.index, size=km_blank_count, replace=False)
    df_raw.loc[km_blank_indices, 'km_driven'] = np.nan

    
    below_2013_indices = df_raw[df_raw['model_year'] < 2013].index
    owner_blank_count = len(below_2013_indices) // 2
    owner_blank_indices = np.random.choice(below_2013_indices, size=owner_blank_count, replace=False)
    df_raw.loc[owner_blank_indices, 'owner_count'] = np.nan

    
    price_cutoff = df_raw['price_inr'].quantile(0.95)
    df_raw.loc[df_raw['price_inr'] >= price_cutoff, 'price_inr'] = np.nan

    df_raw.to_csv('bike_listings_raw.csv', index=False)
    print(f"Saved 'bike_listings_raw.csv' with shape: {df_raw.shape}")
    print(f"Price 95th Percentile Cut-off: Rs {price_cutoff:,.2f}")
    print("\nMissing Value Counts:")
    print(df_raw.isna().sum())

    # -------------------------------------------------------------------------
    # Task 2: Build missing_report & Profile Mechanisms
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Missing Data Auditing & Mechanism Profiling...")
    missing_counts = df_raw.isna().sum()
    missing_percentages = (missing_counts / len(df_raw)) * 100

    mechanisms_map = {
        'listing_id': 'None',
        'brand': 'None',
        'city': 'None',
        'model_year': 'None',
        'km_driven': 'MCAR',
        'owner_count': 'MAR',
        'price_inr': 'MNAR'
    }

    missing_report = pd.DataFrame({
        'column': df_raw.columns,
        'missing_count': missing_counts.values,
        'missing_pct': missing_percentages.values.round(2),
        'mechanism': [mechanisms_map[col] for col in df_raw.columns]
    })

    print("\nMissing Report:")
    print(missing_report.to_string(index=False))

    complete_rows = int(df_raw.notnull().all(axis=1).sum())
    print(f"\nFully complete rows count (using notnull): {complete_rows}")

    below_2013_rate = df_raw[df_raw['model_year'] < 2013]['owner_count'].isna().mean() * 100
    gte_2013_rate = df_raw[df_raw['model_year'] >= 2013]['owner_count'].isna().mean() * 100
    print(f"owner_count missing rate - Model Year < 2013 : {below_2013_rate:.2f}%")
    print(f"owner_count missing rate - Model Year >= 2013: {gte_2013_rate:.2f}%")

    # -------------------------------------------------------------------------
    # Task 3: DropNA Strategies (how='any', thresh=6, axis=1 thresh=360)
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Evaluating dropna Strategies...")
    drop_any = df_raw.dropna(how='any')
    drop_thresh = df_raw.dropna(thresh=6)
    drop_cols = df_raw.dropna(axis=1, thresh=360)

    comparison_summary = pd.DataFrame([
        {
            'DataFrame': 'Raw Data',
            'Row Count': len(df_raw),
            'Column Count': df_raw.shape[1],
            'Mean Price (INR)': round(df_raw['price_inr'].mean(), 2)
        },
        {
            'DataFrame': 'drop_any',
            'Row Count': len(drop_any),
            'Column Count': drop_any.shape[1],
            'Mean Price (INR)': round(drop_any['price_inr'].mean(), 2)
        },
        {
            'DataFrame': 'drop_thresh',
            'Row Count': len(drop_thresh),
            'Column Count': drop_thresh.shape[1],
            'Mean Price (INR)': round(drop_thresh['price_inr'].mean(), 2)
        }
    ])

    print("\nDropNA Comparison Table:")
    print(comparison_summary.to_string(index=False))
    print(f"\ndrop_cols surviving columns (thresh=360): {drop_cols.columns.tolist()}")

    # -------------------------------------------------------------------------
    # Task 4: Imputation with fillna, ffill, bfill & Evaluation
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Imputing Missing Values ('bikes_filled')...")
    bikes_filled = df_raw.copy()

   
    km_median = bikes_filled['km_driven'].median()
    bikes_filled['km_driven'] = bikes_filled['km_driven'].fillna(km_median)

    
    owner_mode = bikes_filled['owner_count'].mode()[0]
    bikes_filled['owner_count'] = bikes_filled['owner_count'].fillna(owner_mode)

    
    bikes_filled = bikes_filled.sort_values(by='model_year')
    bikes_filled['price_inr'] = bikes_filled['price_inr'].ffill().bfill()
    bikes_filled = bikes_filled.sort_index()

    
    raw_mean = df_raw['price_inr'].mean()
    drop_any_mean = drop_any['price_inr'].mean()
    filled_mean = bikes_filled['price_inr'].mean()

    print("\nMean Price (INR) Across Methods:")
    print(f" - Raw Data (Non-Missing) : Rs {raw_mean:,.2f}")
    print(f" - drop_any Complete Cases: Rs {drop_any_mean:,.2f}")
    print(f" - bikes_filled (Imputed) : Rs {filled_mean:,.2f}")

    total_nulls = int(bikes_filled.isna().sum().sum())
    assert total_nulls == 0, f"Found {total_nulls} missing values!"
    print(f"\nZero missing values confirmed ({total_nulls} remaining nulls).")

    bikes_filled.to_csv('bike_listings_s6.csv', index=False)
    print("Saved cleaned dataset to 'bike_listings_s6.csv'.")
    print("\nSession 6 pipeline completed successfully!")

if __name__ == '__main__':
    main()
