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

print("Display only customer and amount columns:")
print(df[["customer", "amount"]])

print("\nFind all transactions with amount greater than 50000:")
filtered_amount = df[df["amount"]>50000]
print(filtered_amount)

print("\nFind all transactions with status 'SUCCESS':")
filtered_status = df[df["status"] == "SUCCESS"]
print(filtered_status)

print("\nFind Success transactions with amount greater than 50000:")
filtered_success_amt = df[
    (df["status"] == "SUCCESS") & 
    (df["amount"] > 50000)]
print(filtered_success_amt)

print("\nFind transactions that are FAILED OR PENDING:")
filtered_failed_pending = df[
    (df["status"] == "FAILED") |
    (df["status"] == "PENDING")
    ]
print(filtered_failed_pending)

print("\nFind transactions that are not SUCCESS:")
filtered_not_success = df[df["status"] != "SUCCESS"]
print(filtered_not_success)

print("\nFind all transactions belonging to Chennai")
filtered_chennai = df[df["city"] == "Chennai"]
print(filtered_chennai)

print("\nFind success transactions belonging to Chennai with amount greater than 20000:")
filtered_success_chennai = df[
    (df["status"] == "SUCCESS") &
    (df["city"] == "Chennai") &
    (df["amount"] > 20000)
]
print(filtered_success_chennai)