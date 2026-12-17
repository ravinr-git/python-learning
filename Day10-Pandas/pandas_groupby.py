import pandas as pd

transactions = {
    "transaction_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": [
        "Arun", "Meera", "John", "Priya",
        "Sam", "David", "Anita", "Rahul"
    ],
    "amount": [25000, 45000, 60000, 95000, 35000, 80000, 15000, 55000],
    "status": [
        "SUCCESS", "FAILED", "SUCCESS", "SUCCESS",
        "PENDING", "SUCCESS", "FAILED", "PENDING"
    ],
    "city": [
        "Chennai", "Bangalore", "Chennai", "Mumbai",
        "Bangalore", "Mumbai", "Chennai", "Delhi"
    ]
}
df = pd.DataFrame(transactions)
print("Total transaction amount by status")
txn_amt = df.groupby("status")["amount"].sum()
print(txn_amt)

print("\nNumber of transactions by status")
txn_count = df.groupby("status")["transaction_id"].count()
print(txn_count)

print("\nAverage transaction amount by status")
txn_avg = df.groupby("status")["amount"].mean()
print(txn_avg)

print("\nMaximum transaction amount by status")
txn_max = df.groupby("status")["amount"].max()
print(txn_max)

print("\nTotal transaction amount by city")
txn_amt_city = df.groupby("city")["amount"].sum()
print(txn_amt_city)

print("\nTotal transaction amount by city and status")
txn_amt_city_status = df.groupby(["city", "status"])["amount"].sum()
print(txn_amt_city_status)

print("\nCalculate total transaction amount by status using agg()")
txn_amt_agg = df.groupby("status")["amount"].agg(
    ["sum", "mean", "min", "max", "count"])
print(txn_amt_agg)

result = df.groupby("status")["amount"].sum().reset_index()
print("\nTotal transaction amount by status with reset_index()")
print(result)