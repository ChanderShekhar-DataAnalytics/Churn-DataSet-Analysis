# 📊 Customer Churn Data Analytics (End-to-End Project)

## 📌 Project Overview
An end-to-end data analytics project focused on identifying the key drivers behind customer attrition (**Churn**) and uncovering actionable strategies to improve customer retention. The workflow combines **Excel**, **Python**, **MySQL**, and **Power BI**—from raw data cleaning and exploratory analysis to SQL querying and interactive dashboarding.

---

## 🎯 Business Objectives
- Calculate the overall **Customer Churn Rate** and revenue lost due to churn.
- Analyze churn patterns across **Tenure Groups**, **Contract Types**, **Subscription Plans**, and **Payment Methods**.
- Segment customers by value and risk level to recommend targeted retention strategies.

---

## 🛠️ Tech Stack & Workflow

| Tool | Role in Project |
| :--- | :--- |
| **Microsoft Excel** | Initial data inspection, quick summary checks, and `.xlsx` to `.csv` formatting |
| **Python (`pandas`, `numpy`)** | Data cleaning, handling missing/null values, feature engineering (e.g., Tenure Groups), and EDA |
| **MySQL** | Relational data storage, aggregations, segmentation queries, and KPI extraction |
| **Power BI** | Data modeling, DAX measures, and interactive executive dashboard visualization |

---

## 📂 Repository Structure
```text
│── Churn_clean_project.csv              # Raw dataset (CSV format for direct GitHub preview)
│── customer_churn_cleaned.xlsx          # Cleaned workbook & reference sheets
│── Churn_DataSet_Project.py                # Python script/notebook for cleaning & exploration
│── churn_analysis_queries.sql           # MySQL queries for KPIs & customer segmentation
│── Churn DataSet Analysis Project.pbit  # Interactive Power BI report file.
├── images/
│   └── Churn DataSet Analysis dashboard.png        # High-resolution screenshot of Power BI dashboard
└── README.md
```

---

## 🔄 Data Pipeline & Methodology
1. **Excel Exploration:** Reviewed raw schema, checked column data types, and exported sheets to UTF-8 `.csv` for seamless ingestion.
2. **Python Cleaning & Feature Engineering:**
   - Handled missing/blank entries (e.g., converting `TotalCharges` to numeric and imputing/dropping nulls).
   - Removed duplicate customer records and standardized categorical labels.
   - Created derived columns such as **Tenure Groups** (`0–12 Months`, `13–24 Months`, `25–48 Months`, `48+ Months`) and **Charge Brackets**.
3. **MySQL Analysis:**
   - Imported cleaned data into a MySQL database (`churn_db`).
   - Wrote SQL queries using `GROUP BY`, `CASE WHEN`, CTEs, and window functions to calculate churn rates across demographics, contracts, and services.
4. **Power BI Dashboarding:**
   - Built custom **DAX measures** (`Total Customers`, `Churned Customers`, `Churn Rate %`, `Monthly Revenue Lost`).
   - Designed an interactive multi-view report with slicers for Contract Type, Tenure Group, and Payment Method.

---

## 📸 Power BI Dashboard Preview

![image alt](https://github.com/ChanderShekhar-DataAnalytics/Churn-DataSet-Analysis/blob/e197c35a99aad6e99b67a02cd63aede744b319ec/image/Churn%20DataSet%20Analytics%20dashboard.png)

---

## 💡 Actionable Business Recommendations
1. **Promote Annual Contracts:** Offer discounted upgrades or loyalty perks to convert high-risk **month-to-month** users into 1-year or 2-year plans.
2. **Strengthen First-Year Onboarding:** Launch targeted check-ins and engagement campaigns during the critical **0–12 month** window.
3. **Incentivize Auto-Pay Adoption:** Provide small billing credits to shift customers away from high-churn manual payment methods.

---

## 🚀 How to Run / Explore This Project
1. **View Data Directly:** Open `Churn_clean_Project.csv` right inside GitHub to inspect the table.
2. **Python Notebook:** Run `Churn_DataSet_Project.py` using Jupyter Notebook or VS Code (`pip install pandas numpy openpyxl`).
3. **MySQL Queries:** Execute `sql/churn_analysis_queries.sql` in MySQL Workbench after importing the cleaned CSV.
4. **Power BI Report:** Download `powerbi/customer_churn_dashboard.pbix` and open it in Power BI Desktop to interact with filters.
