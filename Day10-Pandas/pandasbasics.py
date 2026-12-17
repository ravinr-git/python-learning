import pandas as pd

transactions = {
    "transaction_id": [101, 102, 103, 104, 105],
    "customer": ["Arun", "Meera", "John", "Priya", "Sam"],
    "amount": [25000, 45000, 60000, 95000, 35000],
    "status": ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS", "PENDING"]
}

df = pd.DataFrame(transactions)

print("Complete DataFrame:")
print(df)

print("\nDisplay only customer column:")
print(df["customer"])

print("\nDisplay first 3 records:")
print(df.head(3))

print("\nFind the number of rows and columns:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\nDisplay the column names:")
print(df.columns.tolist())

print("\nDisplay the data types of each column:")
print(df.dtypes)

print("\nCalculate the total transaction amount:")
print(f"Total Amount: {df['amount'].sum()}")

print("Display transactions with amount greater than 40000:")
print(df[df['amount'] > 40000])