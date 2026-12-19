from collections import Counter
transactions = [
    {"id": 101, "amount": 25000, "status": "SUCCESS"},
    {"id": 102, "amount": 15000, "status": "FAILED"},
    {"id": 103, "amount": 35000, "status": "SUCCESS"},
    {"id": 104, "amount": 10000, "status": "PENDING"},
    {"id": 105, "amount": 45000, "status": "SUCCESS"},
    {"id": 106, "amount": 20000, "status": "FAILED"},
    {"id": 107, "amount": 30000, "status": "SUCCESS"},
    {"id": 108, "amount": 12000, "status": "PENDING"},
]

status_count = Counter(
    record["status"] for record in transactions
)
print(status_count.items())
print("\nTransactions status summary:")
for status, count in status_count.items():
    print(status,count)

print("\nNumber of Successful records:",status_count["SUCCESS"])
print("\nNumber of Failed records:",status_count["FAILED"])
print("\nThe two most common statuses are:",status_count.most_common(2))

new_transactions = [
    {"id": 109, "amount": 18000, "status": "SUCCESS"},
    {"id": 110, "amount": 22000, "status": "FAILED"},
    {"id": 111, "amount": 14000, "status": "SUCCESS"},
]
'''new_status_count = Counter(
    record["status"] for record in new_transactions
)
status_count.update(new_status_count)'''
status_count.update(
    record["status"] for record in new_transactions
)
print("\nTransactions status summary:")
for status, count in status_count.items():
    print(status,count)