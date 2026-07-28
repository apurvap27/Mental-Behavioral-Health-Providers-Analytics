import pandas as pd
import sqlite3
import os

# Path setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

DB_PATH = os.path.join(PROJECT_DIR, "mental_health.db")

# Database check
if not os.path.exists(DB_PATH):
    print("Database not found. Please run table creation script first.")
else:
    conn = sqlite3.connect(DB_PATH)

#Load tables
    df_fact = pd.read_sql("SELECT * FROM therapy_sessions", conn)
    df_patients = pd.read_sql("SELECT * FROM patients", conn)

# Datetime conversion
    df_fact["Created_At"] = pd.to_datetime(df_fact["Created_At"])
    print("\nFINAL KPI\n")

    # CONTEXT METRICS
    total_patients = df_patients["Patient_ID"].nunique()
    total_cities = df_patients["City"].nunique()

    print(f"Total Patients: {total_patients}")
    print(f"Service Reach (Cities): {total_cities}\n")

  # 1. Patient Inflow Rate (Year-wise)
    patient_inflow = (
    df_fact
    .groupby(df_fact["Created_At"].dt.year)["Patient_ID"]
    .nunique()
    .sort_index()
    )

    print("1. Patient Inflow Rate (Year-wise):")
for year, count in patient_inflow.items():
    print(f"Year {year}: {count}")

    # 2. Attendance Completion Rate
    attendance_rate = df_fact["Attendance_Rate"].mean()
    print(f"2. Attendance Completion Rate: {attendance_rate:.2%}\n")

    # 3. Therapy Completion Rate
    completion_rate = (df_fact["Case_Status"] == "Completed").mean()
    print(f"3. Therapy Completion Rate: {completion_rate:.2%}\n")

    # 4. Patient Drop-Out Rate
    dropout_rate = (df_fact["Case_Status"] == "Dropped").mean()
    print(f"4. Patient Drop-Out Rate: {dropout_rate:.2%}\n")

    # 5. High Risk Patient Ratio
    high_risk_rate = (df_fact["High_Risk_Flag"] == "1").mean()
    print(f"5. High Risk Patient Ratio: {high_risk_rate:.2%}\n")

    conn.close()
    print("KPI CALCULATION COMPLETED SUCCESSFULLY")
