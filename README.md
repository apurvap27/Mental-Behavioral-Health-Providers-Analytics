# 🧠 Mental & Behavioral Health Providers Analytics

An end-to-end automated analytics pipeline that transforms raw Mental & Behavioral Health provider data into actionable healthcare insights using Python, SQLite, and Power BI.

## 🎯 Project Objective

This project automates the complete healthcare analytics workflow — from raw data auditing and cleaning to feature engineering, Star Schema modelling, SQL-based KPI generation, and interactive Power BI reporting.

The pipeline is designed to process future datasets with the same schema with minimal manual intervention.

## 🛠 Tech Stack

* **Programming:** Python
* **Data Processing:** Pandas, NumPy
* **Database:** SQLite
* **Data Modelling:** Star Schema
* **Business Intelligence:** Power BI

## 📊 Power BI Dashboard

The report follows a two-page business story:

### Page 1 — Executive Performance Dashboard

Provides a high-level overview of mental health service performance, including patient volume, attendance rate, therapy completion, provider workload, patient engagement, program performance, and overall healthcare KPIs.

### Page 2 — Risk & Performance Dashboard

Focuses on patient risk analysis and provider performance, including high-risk patient ratio, case status distribution, attendance by program type, therapy completion, program outcome index, and provider-wise performance analysis.

Together, the two pages move from **organizational performance → patient risk & provider performance**.

## ❓ Business Questions Answered

* What percentage of patients are classified as high risk?
* How effective are therapy programs in terms of completion and attendance?
* Which mental health programs achieve better patient outcomes?
* How are Active, Completed, Dropped, and On Hold cases distributed?
* Which providers manage the highest patient workload?
* Which providers maintain better patient attendance?
* Which cities and programs require additional healthcare support?

## 💡 Key Insights

* Approximately **32.73%** of patients are classified as High Risk.
* Therapy Completion Rate stands at **24.6%**, highlighting opportunities to improve patient retention.
* Attendance across most programs remains between **45–50%**, indicating moderate patient engagement.
* Active cases represent the largest share of total patient records.
* Depression Care and Anxiety Management programs demonstrate comparatively stronger outcomes.
* Provider performance varies across different therapy programs, indicating the need for balanced workload distribution.
* A significant number of patients discontinue therapy before completion, affecting overall program effectiveness.

## ✅ Business Recommendations

* Prioritize early intervention for High Risk patients.
* Strengthen patient follow-up to improve therapy completion rates.
* Implement engagement strategies to increase attendance across programs.
* Optimize provider workload for improved healthcare delivery.
* Focus additional resources on lower-performing mental health programs.
* Continuously monitor provider performance using interactive dashboards.
* Support data-driven decision-making for better patient care and program planning.
