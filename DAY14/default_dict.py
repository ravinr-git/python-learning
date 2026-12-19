from collections import defaultdict

transactions = [
    {"status": "SUCCESS", "amount": 25000},
    {"status": "FAILED", "amount": 15000},
    {"status": "SUCCESS", "amount": 35000},
    {"status": "PENDING", "amount": 10000},
    {"status": "FAILED", "amount": 20000}
]

status_totals = defaultdict(int)
#status_totals = []
for record in transactions:
    status = record["status"]
    amount = int(record["amount"])
    status_totals[status] += amount

print(status_totals)