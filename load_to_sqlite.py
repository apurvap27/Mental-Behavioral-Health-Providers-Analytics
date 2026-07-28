import pandas as pd
import sqlite3
import os

 
# 1. PATH SETUP

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

CSV_PATH = os.path.join(
    PROJECT_DIR, "data", "cleaned", "mental_health_dataset_cleaned.csv"
)
DB_PATH = os.path.join(PROJECT_DIR, "mental_health.db")


# 2. CONNECT TO SQLITE

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()


# 3. LOAD CLEANED CSV

df = pd.read_csv(CSV_PATH)

# Load into TEMP table
df.to_sql("therapy_sessions_temp", conn, if_exists="replace", index=False)


print("TABLE CREATION STARTED")


# 4. DIMENSION TABLES

#  PATIENTS DIMENSION 
cursor.execute("DROP TABLE IF EXISTS patients")
cursor.execute("""
CREATE TABLE patients AS
SELECT DISTINCT
    Patient_ID,
    Age,
    Gender,
    City,
    Age_Group,
    Case_Status
FROM therapy_sessions_temp
""")

print("\n[TABLE PREVIEW: patients (Top 5 rows)]")
print(pd.read_sql("SELECT * FROM patients LIMIT 5", conn))


#  PROVIDERS DIMENSION 
cursor.execute("DROP TABLE IF EXISTS providers")
cursor.execute("""
CREATE TABLE providers AS
SELECT DISTINCT
    Provider_ID,
    Provider_Name
FROM therapy_sessions_temp
""")

print("\n[TABLE PREVIEW: providers (Top 5 rows)]")
print(pd.read_sql("SELECT * FROM providers LIMIT 5", conn))


#  PROGRAMS DIMENSION 
cursor.execute("DROP TABLE IF EXISTS programs")
cursor.execute("""
CREATE TABLE programs AS
SELECT DISTINCT
    Program_ID,
    Program_Type,
    Therapy_Type
FROM therapy_sessions_temp
""")

print("\n[TABLE PREVIEW: programs (Top 5 rows)]")
print(pd.read_sql("SELECT * FROM programs LIMIT 5", conn))



# 5. FACT TABLE

cursor.execute("DROP TABLE IF EXISTS therapy_sessions")
cursor.execute("""
CREATE TABLE therapy_sessions AS
SELECT
    Patient_ID,
    Provider_ID,
    Program_ID,
    Total_Sessions_Assigned,
    Sessions_Attended,
    Attendance_Rate,
    Engagement_Level,
    High_Risk_Flag,
    Case_Status,
    Created_At
FROM therapy_sessions_temp
""")

print("\n[TABLE PREVIEW: therapy_sessions (Top 5 rows)]")
print(pd.read_sql("SELECT * FROM therapy_sessions LIMIT 5", conn))

# 6. CLEANUP

cursor.execute("DROP TABLE therapy_sessions_temp")

conn.commit()
conn.close()


print("DATABASE TABLES CREATED AND DATA LOADED SUCCESSFULLY")
print(f"Database Location: {DB_PATH}")

