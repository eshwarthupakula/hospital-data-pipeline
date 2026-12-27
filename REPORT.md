# Cleveland Clinic Hospital Data Pipeline - Project Report

## Objective
Build an ETL pipeline to load 8 hospital datasets into PostgreSQL and analyse branch revenue, diagnoses, insurance claims and data quality using SQL.

## Datasets
Branches, Doctors (200), Patients (2,300), Appointments (12,000), Billing (5,000), Lab Reports (7,500), Prescriptions (9,000), Surgeries (1,500)

## Approach
1. Cleaned and loaded CSV data into PostgreSQL using Python, Pandas and SQLAlchemy (src/etl.py)
2. Wrote SQL analysis queries (sql/analysis.sql)
3. Generated charts with Matplotlib (src/charts.py)

## Key Findings
- Top revenue branch: CL09 with ~13.88M from 515 bills
- Top diagnosis: Arthritis (1,260 cases), followed by Sciatica and Bronchitis
- 1,727 insurance claims were rejected, worth ~4.46M
- Data quality issue: appointments contain 11,999 distinct doctor IDs, none matching the 200 doctors in the doctors table

## Recommendations
- Investigate rejected claims worth ~4.46M to recover revenue
- Fix doctor ID mapping between appointments and doctors tables before doctor-level reporting
- Plan capacity for Arthritis, Sciatica and Bronchitis cases

## Charts
![Revenue by Branch](reports/revenue_by_branch.png)
![Top Diagnoses](reports/top_diagnoses.png)
![Monthly Appointments](reports/monthly_appointments.png)