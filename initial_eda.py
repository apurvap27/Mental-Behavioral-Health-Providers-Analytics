import os
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.normpath(
    os.path.join(SCRIPT_DIR, "..", "data", "raw", "mental_health_dataset.csv")
)

#   Load Dataset 
print(f"[INFO] Looking for file at: {FILE_PATH}")
df = pd.read_csv(FILE_PATH)

#  Basic Dataset Overview 
print(" 1. DATA HEAD ")
print(df.head())

print("\n 2. DATA SHAPE")
print(df.shape)

print("\n 3. DATA INFO")
df.info()

print("\n 4. MISSING VALUES COUNT")
print(df.isnull().sum())

# Categorical Value Counts 
print("\n 5. VALUE COUNTS ")
target_columns = [
    "Gender",
    "Program_Type",
    "Therapy_Type",
    "City",
    "Provider_Name",
    "Case_Status",
]

for col in target_columns:
    if col in df.columns:
        print(f"\nValue counts for '{col}':")
        print(df[col].value_counts(dropna=False))
    else:
        print(f"\n[Warning] Column '{col}' not found in dataset.")

#  Logic  Checks 
print("\n 6. Logic CHECK")
session_cols = ["Sessions_Attended", "Total_Sessions_Assigned"]

if all(col in df.columns for col in session_cols):
    anomaly_count = (df["Sessions_Attended"] > df["Total_Sessions_Assigned"]).sum()
    print(f"Sessions Attended > Total Sessions Assigned: {anomaly_count}")
else:
    print("Session tracking columns are missing.")

#  Duplicates Check 
print("\n 7. DUPLICATE ROWS")
print(f"Total Duplicate Rows: {df.duplicated().sum()}")
