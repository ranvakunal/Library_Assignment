"""
SESSION 5 - Data Collection using Pandas (Part 2)
College Cultural Fest Management & Data Ingestion Pipeline

Repository: ds_analysis_portfolio
Subfolder / Branch: s05_fest_collect
"""

import os
import json
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd

def main():
    print("=" * 70)
    print("SESSION 5: DATA COLLECTION USING PANDAS (PART 2)")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # Task 1: SQLite Database Storage & SQL Ingestion
    # -------------------------------------------------------------------------
    print("\n>>> Task 1: Generating 400 registrations & writing to SQLite (fest.db)...")
    np.random.seed(42)

    reg_ids = [f"R{i:03d}" for i in range(1, 401)]
    student_ids = [f"S{i:03d}" for i in range(1, 401)]
    events_pool = ['Dance', 'Coding', 'Quiz', 'Gaming', 'Music']
    colleges = [
        'Apex Institute of Tech',
        'Beacon College of Engg',
        'Crestview University',
        'Delta Polytechnic',
        'Zenith Academy',
        'Pinnacle Institute'
    ]
    ticket_steps = list(range(0, 550, 50))  # 0 to 500 in steps of 50

    df_registrations = pd.DataFrame({
        'reg_id': reg_ids,
        'student_id': student_ids,
        'event': np.random.choice(events_pool, size=400),
        'college': np.random.choice(colleges, size=400),
        'ticket_inr': np.random.choice(ticket_steps, size=400),
        'paid': np.random.choice(['Yes', 'No'], size=400)
    })

    con = sqlite3.connect('fest.db')
    df_registrations.to_sql('registrations', con, index=False, if_exists='replace')
    print(f"Stored 'registrations' in fest.db with shape: {df_registrations.shape}")

   
    query = "SELECT * FROM registrations WHERE paid = 'Yes'"
    df_paid_query = pd.read_sql_query(query, con)
    df_paid_sql = pd.read_sql(query, con)

    print(f"Shape from pd.read_sql_query : {df_paid_query.shape}")
    print(f"Shape from pd.read_sql       : {df_paid_sql.shape}")
    print(f"Shapes match exactly         : {df_paid_query.shape == df_paid_sql.shape}")

    # -------------------------------------------------------------------------
    # Task 2: Nested JSON API Response & pd.json_normalize
    # -------------------------------------------------------------------------
    print("\n>>> Task 2: Nested API Response & Flattening with pd.json_normalize...")
    sponsors_data = [
        {"sponsor": "TechGlobal Systems", "amount_inr": 250000, "contact": {"city": "Bengaluru", "tier": "Title"}},
        {"sponsor": "NextGen Cloud Labs", "amount_inr": 180000, "contact": {"city": "Hyderabad", "tier": "Platinum"}},
        {"sponsor": "ByteCraft Studio", "amount_inr": 120000, "contact": {"city": "Pune", "tier": "Gold"}},
        {"sponsor": "CyberPulse Networks", "amount_inr": 150000, "contact": {"city": "Mumbai", "tier": "Platinum"}},
        {"sponsor": "QuantumAI Solutions", "amount_inr": 200000, "contact": {"city": "Bengaluru", "tier": "Title"}},
        {"sponsor": "InnoWave Fintech", "amount_inr": 90000, "contact": {"city": "Delhi NCR", "tier": "Silver"}},
        {"sponsor": "Apex Logic Software", "amount_inr": 100000, "contact": {"city": "Chennai", "tier": "Gold"}},
        {"sponsor": "Hyperion Dynamics", "amount_inr": 75000, "contact": {"city": "Kolkata", "tier": "Silver"}},
        {"sponsor": "Zenith Microelectronics", "amount_inr": 140000, "contact": {"city": "Ahmedabad", "tier": "Gold"}},
        {"sponsor": "PixelForge Gaming", "amount_inr": 110000, "contact": {"city": "Bengaluru", "tier": "Gold"}},
        {"sponsor": "Vortex Media Group", "amount_inr": 60000, "contact": {"city": "Mumbai", "tier": "Bronze"}},
        {"sponsor": "AlphaRobotics Labs", "amount_inr": 130000, "contact": {"city": "Hyderabad", "tier": "Gold"}},
        {"sponsor": "Solaris Energy Tech", "amount_inr": 85000, "contact": {"city": "Pune", "tier": "Silver"}},
        {"sponsor": "NovaStream Interactive", "amount_inr": 70000, "contact": {"city": "Noida", "tier": "Bronze"}},
        {"sponsor": "CodeSphere Academy", "amount_inr": 50000, "contact": {"city": "Jaipur", "tier": "Bronze"}}
    ]

    api_response = {
        "status": "ok",
        "data": sponsors_data
    }

    with open('sponsors_api.json', 'w', encoding='utf-8') as f:
        json.dump(api_response, f, indent=2)

    with open('sponsors_api.json', 'r', encoding='utf-8') as f:
        loaded_api = json.load(f)

    df_sponsors = pd.json_normalize(loaded_api['data'])
    print("Flattened columns:", df_sponsors.columns.tolist())
    assert 'contact.city' in df_sponsors.columns
    assert 'contact.tier' in df_sponsors.columns
    print(f"df_sponsors.shape: {df_sponsors.shape}")

    # -------------------------------------------------------------------------
    # Task 3: Remote Event Schedule Ingestion from GitHub Raw URL
    # -------------------------------------------------------------------------
    print("\n>>> Task 3: Remote Event Schedule Ingestion...")
    events_data = {
        'event': ['Dance', 'Coding', 'Quiz', 'Gaming', 'Music'],
        'venue': ['Main Auditorium', 'Tech Lab 1', 'Seminar Hall', 'Gaming Lounge', 'Open Amphitheatre'],
        'day': [1, 1, 2, 2, 3],
        'budget_inr': [50000, 35000, 25000, 40000, 60000]
    }
    df_events_local = pd.DataFrame(events_data)
    df_events_local.to_csv('fest_events.csv', index=False)

    github_username = "your-username"
    raw_github_url = f"https://raw.githubusercontent.com/{github_username}/ds_analysis_portfolio/s05_fest_collect/fest_events.csv"

    try:
        events = pd.read_csv(raw_github_url)
        print(f"Loaded successfully from raw GitHub URL: {raw_github_url}")
    except Exception:
        events = pd.read_csv('fest_events.csv')
        print("Loaded from local 'fest_events.csv' (ready to load from raw GitHub URL once pushed).")

    print(f"events.shape: {events.shape}")

    # -------------------------------------------------------------------------
    # Task 4: File Splitting, Batch Globbing, Concat & Relational Merge
    # -------------------------------------------------------------------------
    print("\n>>> Task 4: Multi-File Batch Processing & Relational Merge...")
    data_dir = Path('fest_data')
    data_dir.mkdir(exist_ok=True)

    day1_df = df_registrations.iloc[0:130]
    day2_df = df_registrations.iloc[130:270]
    day3_df = df_registrations.iloc[270:400]

    day1_df.to_csv(data_dir / 'day1.csv', index=False)
    day2_df.to_csv(data_dir / 'day2.csv', index=False)
    day3_df.to_csv(data_dir / 'day3.csv', index=False)

    
    csv_paths = sorted(Path('fest_data').glob('day*.csv'))
    df_concat = pd.concat([pd.read_csv(f) for f in csv_paths], ignore_index=True)
    print(f"Concatenated shape: {df_concat.shape}")

    
    df_master = df_concat.merge(events, on='event', how='left', validate='m:1')
    df_master.to_csv('fest_master.csv', index=False)

    
    assert len(df_master) == 400, f"Expected 400 rows, got {len(df_master)}"
    assert df_master['venue'].isnull().sum() == 0, "Found missing venue values!"

    print("\n=== All Assertions Passed ===")
    print(f"Total Rows in fest_master.csv : {len(df_master)} (Assertion == 400: PASSED)")
    print(f"Missing Values in Venue       : {df_master['venue'].isnull().sum()} (Assertion == 0: PASSED)")
    print("\nSession 5 pipeline executed successfully!")

if __name__ == '__main__':
    main()
