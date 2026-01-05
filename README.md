# XPO Logistics – Quarterly Cash Flow Analysis

## Project Overview
This project analyzes the **quarterly cash flow performance of XPO Logistics** using real financial data sourced from **Yahoo Finance**.  
The goal is to demonstrate how accounting knowledge can be combined with **Python, SQL Server, and Power BI** to generate clear financial insights and professional dashboards.

---

## Objectives
- Analyze **Operating Cash Flow** on a quarterly basis
- Measure **Quarter-over-Quarter (QoQ) changes and growth**
- Build a clean data pipeline from raw data to visualization
- Present financial insights in a **Power BI dashboard**

---

## Tools & Technologies
- **Python**
  - pandas
  - yfinance
  - pyodbc
- **SQL Server**
  - Tables for structured financial data
  - SQL Views for analysis
- **Power BI**
  - KPI Cards
  - Column Charts
  - Line Charts

---

## Project Workflow

### 1. Data Collection
- Financial data is fetched directly from **Yahoo Finance** using Python (`yfinance`).
- Quarterly cash flow data is extracted and saved in raw CSV format.

### 2. Data Cleaning & Preparation
- Raw data is cleaned and transformed using Python:
  - Reshaping the data structure
  - Standardizing dates and amounts
  - Preparing the data for database storage

### 3. Database Design (SQL Server)
- Cleaned data is stored in SQL Server.
- SQL Views are created to:
  - Aggregate quarterly cash flow
  - Calculate previous quarter values
  - Measure QoQ change and growth percentage

### 4. Data Analysis (SQL Views)
Key calculations include:
- Operating Cash Flow per quarter
- Quarter-over-Quarter change
- Quarter-over-Quarter growth rate (%)

### 5. Visualization (Power BI)
The Power BI dashboard includes:
- **KPI Card:** Operating Cash Flow – Latest Quarter
- **KPI Card:** Quarter-over-Quarter Growth (%)
- **Column Chart:** Quarter-over-Quarter Change in Operating Cash Flow
- **Line Chart:** Operating Cash Flow Trend over time

---

## Key Insights
- Identifies quarters with strong or weak cash generation
- Highlights growth trends and seasonal patterns
- Clearly separates operational performance from volatility

---

## Project Structure
Financial_Analysis_Project/
│
├─ main.py
├─ scripts/
│ ├─ fetch_data.py
│ ├─ db_connection.py
│ └─ data_cleaning.py
├─ data/
├─ sqlserver/
│ ├─ create_views.sql
│ └─ db_schema.sql
├─ README.md
└─ requirements.txt

---

## How to Run the Project
1. Install required libraries:
   ```bash
   pip install -r requirements.txt
