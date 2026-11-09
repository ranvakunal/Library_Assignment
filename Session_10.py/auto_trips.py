"""
SESSION 10 - Data Visualization: Matplotlib (Part 1)
Ahmedabad Auto-Rickshaw Fleet Operations & Visual Analytics

Repository: ds_analysis_portfolio
Subfolder / Branch: s10_auto_trips
"""

import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("=" * 70)
    print("SESSION 10: DATA VISUALIZATION: MATPLOTLIB (PART 1)")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: Generate 600 Trips & Daily Line Plot
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Generating 600 auto trips (Seed=42) & line plot...")
    np.random.seed(42)
    n_trips = 600

    trip_ids = [f"TRIP{i:04d}" for i in range(1, n_trips + 1)]
    dates_30 = pd.date_range(start='2025-04-01', periods=30, freq='D')
    trip_dates = pd.Series(np.random.choice(dates_30, size=n_trips))

    areas = ['Navrangpura', 'Maninagar', 'Satellite', 'Vastrapur', 'Paldi']
    area_col = np.random.choice(areas, size=n_trips)

    distance_km = np.random.randint(1, 16, size=n_trips)
    noise = np.random.uniform(-15, 25, size=n_trips)
    fare_inr = np.round(30 + 14 * distance_km + noise, 0).astype(int)

    df_trips = pd.DataFrame({
        'trip_id': trip_ids,
        'trip_date': trip_dates,
        'area': area_col,
        'distance_km': distance_km,
        'fare_inr': fare_inr
    })

    df_trips.to_csv('auto_trips.csv', index=False)
    print(f"Saved 'auto_trips.csv' with shape: {df_trips.shape}")

    df_trips['trip_date'] = pd.to_datetime(df_trips['trip_date'])
    daily_fare = df_trips.set_index('trip_date')['fare_inr'].resample('D').sum()

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(daily_fare.index, daily_fare.values, marker='o', color='#1f77b4', linewidth=2, label='Daily Total Fare')
    ax.set_title("Daily Total Auto-Rickshaw Fare (April 2025)", fontsize=14, fontweight='bold')
    ax.set_xlabel("Date", fontsize=11)
    ax.set_ylabel("Total Fare (INR)", fontsize=11)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend(frameon=True)
    fig.tight_layout()
    fig.savefig('daily_fare_line.png', dpi=150)
    plt.close(fig)
    print("Saved 'daily_fare_line.png'.")

    # -------------------------------------------------------------------------
    # Task 2: Scatter Plot of Distance vs Fare
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Scatter plot of Distance vs Fare...")
    short_trips = df_trips[df_trips['distance_km'] <= 5]
    longer_trips = df_trips[df_trips['distance_km'] > 5]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(short_trips['distance_km'], short_trips['fare_inr'], color='orange', alpha=0.6, label='Trips <= 5 km', s=40)
    ax.scatter(longer_trips['distance_km'], longer_trips['fare_inr'], color='teal', alpha=0.6, label='Longer Trips (> 5 km)', s=40)
    ax.set_title("Auto-Rickshaw Fare vs Distance", fontsize=14, fontweight='bold')
    ax.set_xlabel("Distance (km)", fontsize=11)
    ax.set_ylabel("Fare (INR)", fontsize=11)
    ax.legend(frameon=True)
    ax.grid(True, linestyle='--', alpha=0.5)
    fig.tight_layout()
    fig.savefig('fare_vs_distance.png', dpi=150)
    plt.close(fig)
    print("Saved 'fare_vs_distance.png'.")

    # -------------------------------------------------------------------------
    # Task 3: Bar Chart of Trips per Area
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Bar chart of Trips per Area...")
    area_counts = df_trips['area'].value_counts()
    bar_colors = ['#2ca02c', '#1f77b4', '#ff7f0e', '#d62728', '#9467bd']

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(area_counts.index, area_counts.values, color=bar_colors, edgecolor='black', alpha=0.85)
    ax.set_title("Auto-Rickshaw Trips per Area in Ahmedabad", fontsize=14, fontweight='bold')
    ax.set_xlabel("Area", fontsize=11)
    ax.set_ylabel("Number of Trips", fontsize=11)

    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2.0, h + 2, f"{int(h)}", ha='center', va='bottom', fontsize=10)

    ax.set_ylim(0, area_counts.max() * 1.15)
    fig.tight_layout()
    fig.savefig('trips_per_area.png', dpi=150)
    plt.close(fig)
    print("Saved 'trips_per_area.png'.")

    # -------------------------------------------------------------------------
    # Task 4: Histogram of Fares with Mean Vertical Line
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Histogram of Fares...")
    mean_fare = df_trips['fare_inr'].mean()

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df_trips['fare_inr'], bins=15, color='#4a90e2', edgecolor='black', alpha=0.75, label='Fare Distribution')
    ax.axvline(mean_fare, color='red', linestyle='--', linewidth=2, label=f"Mean Fare: Rs {mean_fare:.2f}")
    ax.set_title("Distribution of Auto-Rickshaw Fares (15 Bins)", fontsize=14, fontweight='bold')
    ax.set_xlabel("Fare (INR)", fontsize=11)
    ax.set_ylabel("Frequency", fontsize=11)
    ax.legend(frameon=True)
    ax.grid(True, linestyle='--', alpha=0.5)
    fig.tight_layout()
    fig.savefig('fare_hist.png', dpi=150)
    plt.close(fig)
    print("Saved 'fare_hist.png'.")

   
    png_artifacts = ['daily_fare_line.png', 'fare_vs_distance.png', 'trips_per_area.png', 'fare_hist.png']
    print("\n=== Verifying All 4 Chart Artifacts ===")
    for fname in png_artifacts:
        exists = Path(fname).exists()
        print(f" - {fname:<22}: {exists}")
        assert exists, f"Missing file: {fname}"

    print("\nSession 10 pipeline completed successfully!")

if __name__ == '__main__':
    main()
