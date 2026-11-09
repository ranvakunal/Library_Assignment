"""
SESSION 9 - Working with Date & Time Data
UPI Payment Stream Temporal Feature Engineering, Resampling & Timezone Conversion

Repository: ds_analysis_portfolio
Subfolder / Branch: s09_upi_dates
"""

import os
import numpy as np
import pandas as pd

def main():
    print("=" * 70)
    print("SESSION 9: WORKING WITH DATE & TIME DATA")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: Generate 3,000 Transactions & Ingest with Explicit Format
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Generating 3,000 UPI transactions (Seed=42)...")
    np.random.seed(42)
    n_txns = 3000

    txn_ids = [f"TXN{i:05d}" for i in range(1, n_txns + 1)]
    start_date = pd.to_datetime('2025-01-01 00:00:00')
    minutes_offset = np.random.randint(0, 260640, size=n_txns)
    txn_times_series = pd.Series(start_date + pd.to_timedelta(minutes_offset, unit='m'))
    txn_time_str = txn_times_series.dt.strftime('%d/%m/%Y %H:%M')

    amount_inr = np.random.randint(10, 5001, size=n_txns)
    categories = ['Grocery', 'Fuel', 'Recharge', 'Food', 'Bills']
    category_col = np.random.choice(categories, size=n_txns)

    df_raw = pd.DataFrame({
        'txn_id': txn_ids,
        'txn_time': txn_time_str,
        'amount_inr': amount_inr,
        'category': category_col
    })
    df_raw.to_csv('upi_raw.csv', index=False)
    print(f"Saved 'upi_raw.csv' with shape: {df_raw.shape}")

    
    df_upi = pd.read_csv('upi_raw.csv')
    df_upi['txn_time'] = pd.to_datetime(df_upi['txn_time'], format='%d/%m/%Y %H:%M')
    print("Converted txn_time dtypes:")
    print(df_upi.dtypes)

    # -------------------------------------------------------------------------
    # Task 2: Component Extraction & Time Feature Engineering
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Extracting temporal components & engineering time_slot...")
    df_upi['year'] = df_upi['txn_time'].dt.year
    df_upi['month'] = df_upi['txn_time'].dt.month
    df_upi['day'] = df_upi['txn_time'].dt.day
    df_upi['weekday'] = df_upi['txn_time'].dt.day_name()
    df_upi['quarter'] = df_upi['txn_time'].dt.quarter
    df_upi['hour'] = df_upi['txn_time'].dt.hour

    df_upi['is_weekend'] = df_upi['txn_time'].dt.day_of_week.isin([5, 6])
    df_upi['is_month_end'] = df_upi['txn_time'].dt.is_month_end

    
    df_upi['time_slot'] = 'Night'
    df_upi.loc[(df_upi['hour'] >= 5) & (df_upi['hour'] <= 11), 'time_slot'] = 'Morning'
    df_upi.loc[(df_upi['hour'] >= 12) & (df_upi['hour'] <= 16), 'time_slot'] = 'Afternoon'
    df_upi.loc[(df_upi['hour'] >= 17) & (df_upi['hour'] <= 21), 'time_slot'] = 'Evening'

    print("\nTransaction count per time_slot:")
    print(df_upi['time_slot'].value_counts())

    # -------------------------------------------------------------------------
    # Task 3: Resample Aggregations & Assertion Checks
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Resampling Daily, Weekly, Monthly...")
    df_indexed = df_upi.set_index('txn_time').sort_index()
    daily_total = df_indexed['amount_inr'].resample('D').sum()
    weekly_total = df_indexed['amount_inr'].resample('W').sum()
    monthly_total = df_indexed['amount_inr'].resample('ME').sum()

    grand_orig = df_upi['amount_inr'].sum()
    grand_d = daily_total.sum()
    grand_w = weekly_total.sum()
    grand_m = monthly_total.sum()

    print(f"Grand Totals - Original: {grand_orig} | Daily: {grand_d} | Weekly: {grand_w} | Monthly: {grand_m}")
    assert grand_orig == grand_d == grand_w == grand_m, "Grand totals do not match!"
    print("Assertion passed: All 3 totals match!")

    daily_total.to_csv('upi_daily.csv')
    weekly_total.to_csv('upi_weekly.csv')
    monthly_total.to_csv('upi_monthly.csv')
    print("Saved 'upi_daily.csv', 'upi_weekly.csv', 'upi_monthly.csv'.")

    # -------------------------------------------------------------------------
    # Task 4: Timezone Localization, Conversion & Peak Hour Analysis
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Timezone conversions (UTC -> Asia/Kolkata)...")
    df_upi['txn_time_utc'] = df_upi['txn_time'].dt.tz_localize('UTC')
    df_upi['txn_time_ist'] = df_upi['txn_time_utc'].dt.tz_convert('Asia/Kolkata')

    row0_utc = df_upi.loc[0, 'txn_time_utc']
    row0_ist = df_upi.loc[0, 'txn_time_ist']
    print(f"Row 0 Before (UTC) : {row0_utc}")
    print(f"Row 0 After (IST)  : {row0_ist}")
    print(f"Timezone Shift     : {row0_ist.utcoffset()} (Exact +05:30)")

    busiest_utc = int(df_upi['txn_time_utc'].dt.hour.value_counts().idxmax())
    busiest_ist = int(df_upi['txn_time_ist'].dt.hour.value_counts().idxmax())
    print(f"\nBusiest Hour UTC   : {busiest_utc:02d}:00")
    print(f"Busiest Hour IST   : {busiest_ist:02d}:00")

    df_upi.to_csv('upi_clean.csv', index=False)
    print(f"Saved 'upi_clean.csv' with shape: {df_upi.shape}")
    print("\nSession 9 pipeline completed successfully!")

if __name__ == '__main__':
    main()
