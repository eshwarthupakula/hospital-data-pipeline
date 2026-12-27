# Hospital Data Pipeline

ETL pipeline that loads 8 hospital CSV datasets into PostgreSQL, cleans them with Python/Pandas, and analyses revenue, diagnoses, claims and surgeries with SQL.

## Tech Stack
Python, Pandas, SQLAlchemy, PostgreSQL, Matplotlib

## Datasets
Branches, Doctors (200), Patients (2,300), Appointments (12,000), Billing (5,000), Lab Reports (7,500), Prescriptions (9,000), Surgeries (1,500)

## How to Run
1. Create database: CREATE DATABASE hospital_db;
2. Install: pip install -r requirements.txt
3. Run ETL: python src/etl.py
4. Run analysis: psql -U postgres -d hospital_db -f sql/analysis.sql
5. Generate charts: python src/charts.py

## Key Insights
- Top revenue branch: CL09 with ~13.88M from 515 bills
- Top diagnosis: Arthritis (1,260 cases), followed by Sciatica and Bronchitis
- 1,727 insurance claims were rejected, worth ~4.46M
- Data quality issue: appointments contain 11,999 distinct doctor IDs, none matching the 200 doctors in the doctors table

## Charts
![Revenue by Branch](reports/revenue_by_branch.png)
![Top Diagnoses](reports/top_diagnoses.png)
![Monthly Appointments](reports/monthly_appointments.png)