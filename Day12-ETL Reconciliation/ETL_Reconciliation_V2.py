import pandas as pd

source = pd.DataFrame({
    "transaction_id": [101, 102, 103, 104, 105, 106],
    "customer": ["Arun", "Meera", "John", "Priya", "Sam", "David"],
    "amount": [25000, 45000, 60000, 95000, 35000, 80000],
    "status": ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS", "PENDING", "SUCCESS"]
})

target = pd.DataFrame({
    "transaction_id": [101, 102, 103, 104, 106],
    "customer": ["Arun", "Meera", "John", "Priya", "David"],
    "amount": [20000, 45000, 60000, 95000, 80000],
    "status": ["SUCCESS", "SUCCESS", "SUCCESS", "SUCCESS", "SUCCESS"]
})

print("\nInner join with source and target:\n")
inner_join = pd.merge(
    source,
    target,
    on="transaction_id",
    how="inner",
    suffixes=("_source","_target")
)
print(inner_join)

amount_mismatches = inner_join[
    (inner_join["amount_source"] != inner_join["amount_target"]) |
    (inner_join["status_source"] != inner_join["status_target"])
]

'''status_mismatches = inner_join[
    inner_join["status_source"] != inner_join["status_target"]
]'''

amount_mismatches["differences"] = (
    amount_mismatches["amount_source"] -
    amount_mismatches["amount_target"]
)

print("\nAmount and status mismatch in the below transactions:\n",amount_mismatches[["transaction_id", "amount_source", "amount_target","status_source","status_target", "differences"]]
)
