import pandas as pd

files = ["appointments", "billing", "branches", "doctors",
         "lab_reports", "patients", "prescriptions", "surgeries"]

for name in files:
    df = pd.read_csv(f"data/{name}.csv")
    print(name, df.shape)
    print("columns:", list(df.columns))
    print("nulls:", int(df.isna().sum().sum()),
          "duplicates:", int(df.duplicated().sum()))
    print("-" * 50)