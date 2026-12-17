import pandas as pd

transactions = pd.DataFrame({
    "transaction_id": [101, 102, 103, 104, 105],
    "customer_id": ["C001", "C002", "C002", "C003", "C004"],
    "transaction_date": [
        "2024-03-15",
        "2024-06-30",
        "2025-08-15",
        "2025-02-10",
        "2025-04-01"
    ],
    "amount": [25000, 40000, 55000, 60000, 30000]
})

customers = pd.DataFrame({
    "customer_id": ["C001", "C002", "C002", "C003"],
    "customer_name": ["Arun", "Meera", "Meera", "John"],
    "city": ["Chennai", "Bangalore", "Chennai", "Mumbai"],
    "effective_start": [
        "2024-01-01",
        "2024-01-01",
        "2025-07-01",
        "2024-01-01"
    ],
    "effective_end": [
        "2099-01-01",
        "2025-07-01",
        "2099-01-01",
        "2099-01-01"
    ],
    "is_current": ["Y", "N", "Y", "Y"]
})

transactions["transaction_date"] = pd.to_datetime(transactions["transaction_date"])
customers["effective_start"] = pd.to_datetime(customers["effective_start"])
customers["effective_end"] = pd.to_datetime(customers["effective_end"])

candidate_matches = pd.merge(
    transactions,
    customers,
    on="customer_id",
    how="left"
)
'''print("\nIdentifying transactions that didnt find a matching customer version:\n")
missing_customer = candidate_matches[
    candidate_matches["effective_end"].isna()
]'''

matched = candidate_matches[(candidate_matches["transaction_date"] >= candidate_matches["effective_start"]) & 
                            (candidate_matches["transaction_date"] < candidate_matches["effective_end"])
                            ]
print(matched[["transaction_id","customer_id","transaction_date","customer_name","city","amount"]])
unmatched_transactions = transactions[
    ~transactions["transaction_id"].isin(
        matched["transaction_id"]
    )
]

print("\nUnmatched transactions are:\n",unmatched_transactions)

duplicate_matches = matched[
    matched.duplicated(
        subset=["transaction_id"],
        keep=False
    )
]

print("Duplicate transaction matches:")
print(duplicate_matches)

total_input = len(transactions)
total_matched = len(matched)
total_unmatched = len(unmatched_transactions)

print("Input records:", total_input)
print("Matched records:", total_matched)
print("Unmatched records:", total_unmatched)

assert total_input == total_matched + total_unmatched