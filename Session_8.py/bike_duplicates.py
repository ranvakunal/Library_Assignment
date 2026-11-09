"""
SESSION 8 - Data Cleaning (Part 3: Duplicates, Typos, Consistency)
Used Two-Wheeler Deduplication, Fuzzy Typo Correction & Categorical Standardization

Repository: ds_analysis_portfolio
Subfolder / Branch: s08_bike_duplicates
"""

import os
import difflib
import numpy as np
import pandas as pd

def main():
    print("=" * 70)
    print("SESSION 8: DATA CLEANING (PART 3: DUPLICATES, TYPOS, CONSISTENCY)")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: Ingest s7 Data, Inject Exact Duplicates & Relisted Rows
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Loading 'bike_listings_s7.csv' and injecting duplicates...")
    df_s7 = pd.read_csv('bike_listings_s7.csv')

    
    exact_copies = df_s7.sample(25, random_state=42).copy()

    
    relisted = df_s7.sample(10, random_state=101).copy()
    relisted['price_inr'] = relisted['price_inr'] * 0.95

    df_combined = pd.concat([df_s7, exact_copies, relisted], ignore_index=True)
    print(f"Combined shape with duplicates: {df_combined.shape} (Expected: 435 rows)")

    exact_dup_count = int(df_combined.duplicated().sum())
    print(f"Exact copies duplicated() count: {exact_dup_count} (Expected: 25)")
    assert exact_dup_count == 25, f"Expected 25 exact duplicates, found {exact_dup_count}"

    shared_listing_count = int(df_combined.duplicated(subset='listing_id', keep=False).sum())
    print(f"Total rows sharing a listing_id [keep=False]: {shared_listing_count}")

    # -------------------------------------------------------------------------
    # Task 2: Sequential Deduplication (drop_duplicates -> bikes_nodup -> bikes_unique)
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Removing Duplicates in Order...")
   
    bikes_nodup = df_combined.drop_duplicates()
    print(f"Row count after removing exact duplicates [drop_duplicates()]: {len(bikes_nodup)} (Expected: 410 rows)")
    assert len(bikes_nodup) == 410, f"Expected 410 rows, got {len(bikes_nodup)}"

    
    bikes_unique = bikes_nodup.drop_duplicates(subset='listing_id', keep='last').copy()
    print(f"Row count after keeping latest relisted row [keep='last']: {len(bikes_unique)} (Expected: 400 rows)")
    assert len(bikes_unique) == 400, f"Expected 400 rows, got {len(bikes_unique)}"
    assert bikes_unique['listing_id'].nunique() == 400, "listing_id is not unique!"

    # -------------------------------------------------------------------------
    # Task 3: Inconsistencies, Text Normalization & Fuzzy Typo Repair
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Inconsistency Injection & Fuzzy Typo Repair...")
    bikes_inconsistent = bikes_unique.copy()
    np.random.seed(42)

   
    idx_lower = np.random.choice(bikes_inconsistent.index, size=30, replace=False)
    bikes_inconsistent.loc[idx_lower, 'brand'] = bikes_inconsistent.loc[idx_lower, 'brand'].astype(str).str.lower()
    bikes_inconsistent.loc[idx_lower, 'city'] = bikes_inconsistent.loc[idx_lower, 'city'].astype(str).str.lower()

    
    idx_spaces = np.random.choice(bikes_inconsistent.index, size=20, replace=False)
    bikes_inconsistent.loc[idx_spaces, 'brand'] = bikes_inconsistent.loc[idx_spaces, 'brand'].astype(str) + "   "
    bikes_inconsistent.loc[idx_spaces, 'city'] = bikes_inconsistent.loc[idx_spaces, 'city'].astype(str) + "  "

    
    veloce_pool = bikes_inconsistent[bikes_inconsistent['brand'].str.contains('Veloce', case=False)].index
    misp_brand = np.random.choice(veloce_pool, size=12, replace=False)
    bikes_inconsistent.loc[misp_brand, 'brand'] = 'Velose'

    ahmedabad_pool = bikes_inconsistent[bikes_inconsistent['city'].str.contains('Ahmedabad', case=False)].index
    misp_city = np.random.choice(ahmedabad_pool, size=12, replace=False)
    bikes_inconsistent.loc[misp_city, 'city'] = 'Ahmdabad'

    print("Unique brand count BEFORE repair:", bikes_inconsistent['brand'].nunique())
    print("Unique city count BEFORE repair :", bikes_inconsistent['city'].nunique())

    
    valid_brands = ['Veloce', 'Rajhans', 'Sundar', 'Tarang']
    valid_cities = ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot']

    bikes_inconsistent['brand'] = bikes_inconsistent['brand'].astype(str).str.strip().str.title()
    bikes_inconsistent['city'] = bikes_inconsistent['city'].astype(str).str.strip().str.title()

    def fuzzy_repair(series, targets, cutoff=0.8):
        mapping = {}
        for val in series.unique():
            if val not in targets:
                matches = difflib.get_close_matches(val, targets, n=1, cutoff=cutoff)
                if matches:
                    mapping[val] = matches[0]
        return series.replace(mapping)

    bikes_inconsistent['brand'] = fuzzy_repair(bikes_inconsistent['brand'], valid_brands, cutoff=0.8)
    bikes_inconsistent['city'] = fuzzy_repair(bikes_inconsistent['city'], valid_cities, cutoff=0.8)

    print("Unique brand count AFTER repair :", bikes_inconsistent['brand'].nunique())
    print("Unique city count AFTER repair  :", bikes_inconsistent['city'].nunique())
    assert bikes_inconsistent['brand'].nunique() == 4
    assert bikes_inconsistent['city'].nunique() == 4

    # -------------------------------------------------------------------------
    # Task 4: Add Messy 'is_insured', Unify to 1/0 & Assert Schema
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Unifying 'is_insured' and Final Validations...")
    messy_pool = ['Yes', 'yes', 'Y', 'NO', 'no', 'N', ' yes ']
    np.random.seed(42)
    bikes_inconsistent['is_insured'] = np.random.choice(messy_pool, size=len(bikes_inconsistent))

    
    cleaned_insured = bikes_inconsistent['is_insured'].astype(str).str.strip().str.lower()
    truth_map = {'yes': 1, 'y': 1, 'no': 0, 'n': 0}
    bikes_inconsistent['is_insured'] = cleaned_insured.map(truth_map).astype(int)

    
    assert len(bikes_inconsistent) == 400, "Expected 400 rows!"
    assert bikes_inconsistent['listing_id'].nunique() == 400, "listing_id not unique!"
    assert bikes_inconsistent['brand'].nunique() == 4, "Expected 4 brands!"
    assert bikes_inconsistent['city'].nunique() == 4, "Expected 4 cities!"
    assert set(bikes_inconsistent['is_insured'].unique()).issubset({0, 1}), "is_insured contains invalid values!"

    bikes_inconsistent.to_csv('bike_listings_clean.csv', index=False)
    print("Saved 'bike_listings_clean.csv' with shape:", bikes_inconsistent.shape)
    print("\nSession 8 pipeline completed successfully!")

if __name__ == '__main__':
    main()
