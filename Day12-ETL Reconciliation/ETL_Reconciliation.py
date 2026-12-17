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
    "amount": [25000, 45000, 60000, 95000, 80000],
    "status": ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS", "SUCCESS"]
})

source_count = len(source)
target_count = len(target)

print("Source count:", source_count)
print("Target count:", target_count)
print("Difference:", source_count - target_count)

source_amount = source["amount"].sum()
target_amount = target["amount"].sum()

print("Source amount:", source_amount)
print("Target amount:", target_amount)
print("Difference:", source_amount - target_amount)

unexpected_in_target = target[
    ~target["transaction_id"].isin(source["transaction_id"])
]

print("\nRecords present in the source but absent in the target",unexpected_in_target)

missing_from_target = source[
    ~source["transaction_id"].isin(target["transaction_id"])
]
print("\nRecords present in the target but absent in the source\n",missing_from_target)

print("\n Duplicate validation:\n")
duplicate_src_matches = source[
    source.duplicated(
        subset=["transaction_id"],
        keep=False
    )
]
if duplicate_src_matches.empty:
    print("No duplicates in source")
else:
    print("Duplicates present in source")

duplicate_trg_matches = target[
    target.duplicated(
        subset=["transaction_id"],
        keep=False
    )
]
if duplicate_trg_matches.empty:
    print("No duplicates in target")
else:
    print("Duplicates present in target")

status_comparison = pd.concat(
    [
        source.groupby("status").size().rename("source_count"),
        target.groupby("status").size().rename("target_count")
    ],
    axis=1
).fillna(0)

status_comparison["difference"] = (
    status_comparison["source_count"] -
    status_comparison["target_count"]
)

print("\n",status_comparison)

'''print(f"\nReconciliation Report\n"
      f"\nSource count:{source_count} "
      f"\nTarget count :{target_count}"
      f"\nMissing count :{len(missing_from_target)}"
      f"\nunexpected count : {len(unexpected_in_target)}"
      f"\nSource Amount : {source_amount}"
      f"\nTarget Amount : {target_amount}"
      f"\nAmount Difference is : {source_amount - target_amount}"
    )'''
reconciliation_report={
      "Source count" : source_count,
      "Target count" : target_count,
      "Missing count" : len(missing_from_target),
      "unexpected count" : len(unexpected_in_target),
      "Source Amount" : source_amount,
      "Target Amount" : target_amount,
      "Amount Difference is" : source_amount - target_amount
}