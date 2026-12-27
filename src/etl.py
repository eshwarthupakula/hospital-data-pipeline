import os
import pandas as pd
from sqlalchemy import create_engine
engine = create_engine(f"postgresql+psycopg2://postgres:{os.environ['DB_PASSWORD']}@localhost:5432/hospital_db")
files = ["branches","doctors","patients","appointments","billing","lab_reports","prescriptions","surgeries"]
for name in files:
   df = pd.read_csv(f"data/{name}.csv")
   df.columns = [c.strip().lower().replace(" ","_").replace(".","").replace("-","_").replace("(","").replace(")","") for c in df.columns]
   for col in df.columns:
       if "date" in col:
           df[col] = pd.to_datetime(df[col], errors="coerce")
   df.drop_duplicates().to_sql(name, engine, if_exists="replace", index=False)
   print("Loaded", name, len(df))
print("ETL completed")