"""
SESSION 11 - Data Visualization: Matplotlib (Part 2)
Ahmedabad Auto-Rickshaw Fleet Advanced Dashboards & Multi-Axis Analytics

Repository: ds_analysis_portfolio
Subfolder / Branch: s11_auto_subplots
"""

import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("=" * 70)
    print("SESSION 11: DATA VISUALIZATION: MATPLOTLIB (PART 2)")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: Load Data & 2x2 Subplot Grid
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Loading 'auto_trips.csv' and building 2x2 subplot grid...")
    df_auto = pd.read_csv('auto_trips.csv', parse_dates=['trip_date'])
    print(f"Loaded 'auto_trips.csv' with shape: {df_auto.shape}")

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    
    daily_total_fare = df_auto.set_index('trip_date')['fare_inr'].resample('D').sum()
    axes[0, 0].plot(daily_total_fare.index, daily_total_fare.values, marker='o', color='#1f77b4', linewidth=1.8)
    axes[0, 0].set_title("Daily Total Fare (April 2025)", fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel("Date", fontsize=10)
    axes[0, 0].set_ylabel("Total Fare (INR)", fontsize=10)
    axes[0, 0].grid(True, linestyle='--', alpha=0.5)

    
    axes[0, 1].scatter(df_auto['distance_km'], df_auto['fare_inr'], color='#ff7f0e', alpha=0.55, edgecolors='none', s=35)
    axes[0, 1].set_title("Distance vs Fare", fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel("Distance (km)", fontsize=10)
    axes[0, 1].set_ylabel("Fare (INR)", fontsize=10)
    axes[0, 1].grid(True, linestyle='--', alpha=0.5)

    
    area_counts = df_auto['area'].value_counts()
    area_colors = ['#2ca02c', '#1f77b4', '#ff7f0e', '#d62728', '#9467bd']
    axes[1, 0].bar(area_counts.index, area_counts.values, color=area_colors, edgecolor='black', alpha=0.85)
    axes[1, 0].set_title("Trips per Area", fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel("Area", fontsize=10)
    axes[1, 0].set_ylabel("Trip Count", fontsize=10)

    
    axes[1, 1].hist(df_auto['fare_inr'], bins=15, color='#9467bd', edgecolor='black', alpha=0.75)
    axes[1, 1].set_title("Fare Distribution (15 Bins)", fontsize=12, fontweight='bold')
    axes[1, 1].set_xlabel("Fare (INR)", fontsize=10)
    axes[1, 1].set_ylabel("Frequency", fontsize=10)
    axes[1, 1].grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    fig.savefig('trip_grid.png', dpi=150)
    plt.close(fig)
    print("Saved 'trip_grid.png'.")

    # -------------------------------------------------------------------------
    # Task 2: Dual-Axis Chart with twinx()
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Creating dual-axis chart (twinx)...")
    daily_metrics = df_auto.set_index('trip_date').resample('D').agg({
        'fare_inr': 'sum',
        'trip_id': 'count'
    })

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax2 = ax1.twinx()
    color_fare = '#1f77b4'
    color_trips = '#d62728'

    ax1.plot(daily_metrics.index, daily_metrics['fare_inr'], color=color_fare, linewidth=2, marker='o', label='Daily Total Fare (INR)')
    ax1.set_xlabel('Date', fontsize=11)
    ax1.set_ylabel('Total Fare (INR)', color=color_fare, fontsize=11, fontweight='bold')
    ax1.tick_params(axis='y', labelcolor=color_fare)
    ax1.grid(True, linestyle='--', alpha=0.4)

    ax2.plot(daily_metrics.index, daily_metrics['trip_id'], color=color_trips, linewidth=2, linestyle='--', marker='s', label='Daily Trip Count')
    ax2.set_ylabel('Trip Count', color=color_trips, fontsize=11, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor=color_trips)

    
    handles1, labels1 = ax1.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(handles1 + handles2, labels1 + labels2, loc='upper left', frameon=True)
    ax1.set_title("Daily Total Fare vs Daily Trip Count (Dual-Axis Chart)", fontsize=13, fontweight='bold')

    fig.tight_layout()
    fig.savefig('fare_vs_trips_dual.png', dpi=150)
    plt.close(fig)
    print("Saved 'fare_vs_trips_dual.png'.")

    # -------------------------------------------------------------------------
    # Task 3: Boxplot of Fare Distribution per Area (No groupby or Seaborn)
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Area boxplot without groupby or seaborn...")
    areas = ['Navrangpura', 'Maninagar', 'Satellite', 'Vastrapur', 'Paldi']
    area_fare_distributions = [df_auto.loc[df_auto['area'] == a, 'fare_inr'].values for a in areas]

    fig, ax = plt.subplots(figsize=(9, 5))
    bp = ax.boxplot(area_fare_distributions, patch_artist=True)
    box_colors = ['#e1f5fe', '#e8f5e9', '#fff3e0', '#fce4ec', '#f3e5f5']
    for patch, color in zip(bp['boxes'], box_colors):
        patch.set_facecolor(color)
        patch.set_edgecolor('black')

    ax.set_xticklabels(areas, fontsize=11)
    ax.set_title("Fare Distribution by Area in Ahmedabad", fontsize=13, fontweight='bold')
    ax.set_xlabel("Area", fontsize=11)
    ax.set_ylabel("Fare (INR)", fontsize=11)
    ax.grid(True, linestyle='--', alpha=0.4)

    fig.tight_layout()
    fig.savefig('fare_by_area_box.png', dpi=150)
    plt.close(fig)
    print("Saved 'fare_by_area_box.png'.")

    # -------------------------------------------------------------------------
    # Task 4: Peak Fare Annotation, Text Callout, Mean Reference & Verification
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Peak day annotation, ax.text, axhline & assertions...")
    daily_fare_series = df_auto.set_index('trip_date')['fare_inr'].resample('D').sum()
    peak_date = daily_fare_series.idxmax()
    peak_fare = daily_fare_series.max()
    avg_daily_fare = daily_fare_series.mean()

    
    assert peak_date == daily_fare_series.idxmax(), "Peak date does not match idxmax()!"
    print(f"Peak Date: {peak_date.strftime('%Y-%m-%d')} | Peak Fare: Rs {peak_fare:,} | Mean: Rs {avg_daily_fare:,.2f}")

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(daily_fare_series.index, daily_fare_series.values, marker='o', color='#1f77b4', linewidth=2, label='Daily Total Fare')

    
    ax.annotate(
        f"Peak Day: {peak_date.strftime('%d-%b')}",
        xy=(peak_date, peak_fare),
        xytext=(peak_date + pd.Timedelta(days=2), peak_fare + 120),
        arrowprops=dict(facecolor='black', shrink=0.08, width=1.5, headwidth=8),
        fontsize=10,
        fontweight='bold'
    )


    ax.text(
        peak_date,
        peak_fare - 260,
        f"Fare: Rs {peak_fare:,}",
        ha='center',
        fontsize=10,
        fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#fff59d', edgecolor='black', alpha=0.7)
    )

    
    ax.axhline(avg_daily_fare, color='red', linestyle='--', linewidth=1.5, label=f"Average Daily: Rs {avg_daily_fare:,.1f}")
    ax.set_title("Daily Total Fare with Peak Annotation & Average Reference", fontsize=13, fontweight='bold')
    ax.set_xlabel("Date", fontsize=11)
    ax.set_ylabel("Total Fare (INR)", fontsize=11)
    ax.legend(frameon=True, loc='lower right')
    ax.grid(True, linestyle='--', alpha=0.4)

    fig.tight_layout()
    fig.savefig('fare_peak_annotated.png', dpi=150)
    plt.close(fig)
    print("Saved 'fare_peak_annotated.png'.")

    
    png_files = ['trip_grid.png', 'fare_vs_trips_dual.png', 'fare_by_area_box.png', 'fare_peak_annotated.png']
    print("\n=== Verifying All 4 Chart Files ===")
    for fname in png_files:
        exists = Path(fname).exists()
        print(f" - {fname:<25}: {exists}")
        assert exists, f"Missing file: {fname}"

    print("\nSession 11 pipeline completed successfully!")

if __name__ == '__main__':
    main()
