from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "Day09" / "transactions.csv"

df = pd.read_csv(CSV_FILE)

print("Display the first 5 records:")
print(df.head(5))

print("\nDisplay the last 3 records:")
print(df.tail(3))

print("\nDisplay the number of rows and columns:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\nDisplay the column names:")
print(df.columns.tolist())

print("\nDisplay the dataframe information:")
print(df.info())

print("\nDisplay statistical information about the dataframe:")
print(df.describe())

print("\nLoad only amount and status to a new dataframe:")
new_df = pd.read_csv(CSV_FILE, usecols=["amount", "status"])
print(new_df)

print("\nLoad only the first 4 records to a new dataframe using nrows parameter:")
new_df2 = pd.read_csv(CSV_FILE, nrows=4)
print(new_df2)