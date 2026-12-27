import os
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
engine = create_engine(f"postgresql+psycopg2://postgres:{os.environ['DB_PASSWORD']}@localhost:5432/hospital_db")
rev = pd.read_sql("SELECT branch_id, SUM(total_bill) revenue FROM billing GROUP BY branch_id ORDER BY revenue DESC", engine)
rev.plot(kind="bar", x="branch_id", y="revenue", legend=False, title="Revenue by Branch")
plt.tight_layout(); plt.savefig("reports/revenue_by_branch.png"); plt.close()
diag = pd.read_sql("SELECT diagnosis, COUNT(*) cases FROM appointments GROUP BY diagnosis ORDER BY cases DESC LIMIT 10", engine)
diag.plot(kind="barh", x="diagnosis", y="cases", legend=False, title="Top Diagnoses")
plt.tight_layout(); plt.savefig("reports/top_diagnoses.png"); plt.close()
mon = pd.read_sql("SELECT DATE_TRUNC('month', date_of_consultation) AS mon, COUNT(*) appointments FROM appointments GROUP BY mon ORDER BY mon", engine)
mon.plot(x="mon", y="appointments", legend=False, title="Monthly Appointments")
plt.tight_layout(); plt.savefig("reports/monthly_appointments.png"); plt.close()
print("Charts saved")
