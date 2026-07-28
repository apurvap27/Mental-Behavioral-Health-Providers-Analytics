import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

file_path = os.path.join(PROJECT_DIR, "data", "raw", "mental_health_dataset.csv")
output_dir = os.path.join(PROJECT_DIR, "data", "cleaned")

if not os.path.exists(file_path):
    print(f"Error: Raw file '{file_path}' not found.")

else:
    df = pd.read_csv(file_path)

    print("\nMENTAL HEALTH DATA CLEANING START")
    print("\nInitial Shape:", df.shape)
    print("Missing Values (Before Cleaning):")
    print(df.isnull().sum())

    # AGE CLEANING
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

    valid_age_median = df.loc[
        (df["Age"] > 0) & (df["Age"] <= 100), "Age"
    ].median()

    df["Age"] = df["Age"].apply(
        lambda x: valid_age_median if pd.isna(x) or x <= 0 or x > 100 else x
    )

    # GENDER CLEANING
    gender_map = {
        "M": "Male",
        "F": "Female",
        "male": "Male",
        "female": "Female",
        "Unknown": "Other"
    }

    df["Gender"] = df["Gender"].replace(gender_map)
    df["Gender"] = df["Gender"].fillna("Other")
    df["Gender"] = df["Gender"].str.capitalize()

    # CITY CLEANING
    city_map = {
        "mumabi": "Mumbai",
        "delhii": "Delhi",
        "BLR": "Bangalore"
    }

    df["City"] = df["City"].replace(city_map)
    df["City"] = df["City"].replace("", np.nan)
    df["City"] = df["City"].fillna("Unknown")

    # Program to Therapy Standardization
    program_therapy_map = {
        "Anxiety Management": "CBT",
        "Depression Care": "CBT",
        "Trauma Recovery": "EMDR",
        "Substance Abuse Recovery": "Group Therapy",
        "Stress Management": "Mindfulness",
        "Behavioral Therapy": "DBT",
        "Family Counseling": "Family Therapy",
        "Rehabilitation Program": "Physiotherapy"
    }

    df["Therapy_Type"] = df["Program_Type"].map(program_therapy_map)

    # SESSION CLEANING
    df["Total_Sessions_Assigned"] = pd.to_numeric(
        df["Total_Sessions_Assigned"], errors="coerce"
    )

    df["Sessions_Attended"] = pd.to_numeric(
        df["Sessions_Attended"], errors="coerce"
    )

    median_total_sessions = df.loc[
        df["Total_Sessions_Assigned"] > 0,
        "Total_Sessions_Assigned"
    ].median()

    df["Total_Sessions_Assigned"] = df["Total_Sessions_Assigned"].apply(
        lambda x: median_total_sessions if pd.isna(x) or x <= 0 else x
    )

    df["Sessions_Attended"] = df["Sessions_Attended"].apply(
        lambda x: 0 if pd.isna(x) or x < 0 else x
    )

    df["Sessions_Attended"] = np.where(
        df["Sessions_Attended"] > df["Total_Sessions_Assigned"],
        df["Total_Sessions_Assigned"],
        df["Sessions_Attended"]
    )

    # ATTENDANCE RATE RE-CALC
    df["Attendance_Rate"] = (
        df["Sessions_Attended"] / df["Total_Sessions_Assigned"]
    ).round(2)
    df["Attendance_Rate"] = df["Attendance_Rate"].fillna(0)

    # PROVIDER_ID FIX
    provider_map = {
        "Dr. Ananya Sharma": "PR001",
        "Dr. Rohit Mehta": "PR002",
        "Dr. Neha Kapoor": "PR003",
        "Dr. Vikram Singh": "PR004",
        "Dr. Pooja Nair": "PR005",
        "Dr. Aman Verma": "PR006",
        "Dr. Sneha Iyer": "PR007",
        "Dr. Kunal Joshi": "PR008"
    }

    df["Provider_ID"] = df["Provider_ID"].fillna(
        df["Provider_Name"].map(provider_map)
    )

    # CASE STATUS CLEANING
    case_status_map = {
        "complete": "Completed",
        "InProgress": "Active"
    }

    df["Case_Status"] = df["Case_Status"].replace(case_status_map)
    df["Case_Status"] = df["Case_Status"].fillna("Active")

    print(" Cleaning Completed Successfully")
    print("\nData Preview After Cleaning (Top 5 rows):")
    print(df.head(5))

    # Adding new columns
    df["Engagement_Level"] = pd.cut(
        df["Attendance_Rate"],
        bins=[-0.01, 0.4, 0.75, 1.0],
        labels=["Low", "Medium", "High"]
    )
    
    df["Age_Group"] = pd.cut(
        df["Age"],
        bins=[17, 25, 40, 60, 100],
        labels=["18-25", "26-40", "41-60", "60+"],
        include_lowest=True
     )

    df["High_Risk_Flag"] = np.where(
        (df["Attendance_Rate"] < 0.4) & (df["Case_Status"] != "Completed"),
        1, 0
    )

    print("New Columns Added")
    print("\nData Preview After New Columns Added (Top 5 rows):")
    print(df.head(5))

    # CREATED_AT DATE COLUMN (FOR DYNAMIC DASHBOARD)
    np.random.seed(42)

    date_range = pd.date_range(
        start="2023-01-01",
        end="2025-12-31",
        freq="D"
    )

    df["Created_At"] = np.random.choice(
        date_range,
        size=len(df)
    )

    df["Created_At"] = pd.to_datetime(df["Created_At"])

    # SAVE FILE
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    save_path = os.path.join(output_dir, "mental_health_dataset_cleaned.csv")
    df.to_csv(save_path, index=False)

    print("\nFILE CLEANED AND SAVED SUCCESSFULLY")
    print(f"Location: {save_path}")