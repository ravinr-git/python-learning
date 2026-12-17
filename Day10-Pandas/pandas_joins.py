import pandas as pd

transactions = pd.DataFrame({
    "transaction_id": [101, 102, 103, 104],
    "customer_id": ["C001", "C002", "C003", "C004"],
    "amount": [25000, 45000, 60000, 95000]
})

customers = pd.DataFrame({
    "customer_id": ["C001", "C002", "C003", "C005"],
    "customer_name": ["Arun", "Meera", "John", "Priya"],
    "city": ["Chennai", "Bangalore", "Mumbai", "Delhi"]
})

print("Transactions:")
print(transactions)

print("\nCustomers:")
print(customers)

def join_result(join_type):
    result = pd.merge(
        transactions,
        customers,
        on="customer_id",
        how=join_type
    )
    return result

print("\nInner join:",join_result("inner"))
print("\nLeft Join:",join_result("left"))
print("\nOuter Join:",join_result("outer"))
print("\nLeft Join:",join_result("left"))

left_result = pd.merge(
    transactions,
    customers,
    on="customer_id",
    how="left"
)

missing_customers = left_result[
    left_result["customer_name"].isna()
]

print(missing_customers)