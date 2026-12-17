import pandas as pd
import numpy as np

transactions = {
    "transaction_id": [101, 102, 103, 104, 105, 102, 106, 107],
    "customer": ["Arun", "Meera", "John", "Priya", "Sam", "Meera", "David", "Anita"],
    "amount": [25000, np.nan, 60000, 95000, np.nan, 45000, 80000, 15000],
    "status": ["SUCCESS", "FAILED", "SUCCESS", np.nan, "PENDING", "FAILED", "SUCCESS", "UNKNOWN"]
}

df = pd.DataFrame(transactions)

print("\nDisplay the missing value information for every column")
print(df.isnull().sum())

print("\nCount the missing values in each column")
missing_values_count = df.isnull().sum()
print(missing_values_count)

print("\nCalculate the total number of missing values in the DataFrame")
total_missing_values = df.isnull().sum().sum()
print(total_missing_values)

print("\nCreate a new column called amount_was_missing that flags missing amounts")
df['amount_was_missing'] = df['amount'].isnull()
print(df[['amount', 'amount_was_missing']])

print("\nReplace missing amounts with zero")
df["amount"] = df["amount"].fillna(0)
print(df)

print("\nReplace missing status values with 'UNKNOWN'")
df["status"] = df["status"].fillna("UNKNOWN")
print(df)

print("\nCreate a dataframe with records having no missing values")
df_no_missing = df.dropna()
print(df_no_missing)

print("\nIdentify duplicate transaction IDs in the dataframe")
duplicates = df[df.duplicated(subset=['transaction_id'], keep=False)]
print(duplicates)

print("\nRemove duplicate transaction IDs, keeping the first occurrence")
df_no_duplicates = df.drop_duplicates(subset=['transaction_id'], keep='first')
print(df_no_duplicates)