transactions = [
    {"id": 101, "customer": "Arun", "amount": 25000, "status": "SUCCESS"},
    {"id": 102, "customer": "Meera", "amount": 75000, "status": "SUCCESS"},
    {"id": 103, "customer": "John", "amount": 12000, "status": "FAILED"},
    {"id": 104, "customer": "Priya", "amount": 95000, "status": "SUCCESS"},
    {"id": 105, "customer": "Karthik", "amount": 60000, "status": "FAILED"},
    {"id": 106, "customer": "Divya", "amount": 45000, "status": "SUCCESS"}
]

succ_txn = [status for status in transactions 
            if status["status"] == "SUCCESS"]
print (succ_txn)

txn_gt_50k = [status for status in transactions 
            if status["amount"] > 50000]
print (txn_gt_50k)

succ_txn = [status["customer"] for status in transactions 
           if status["status"] == "SUCCESS"] 
print (succ_txn)

sorted_list=sorted(
    transactions,
    key=lambda transaction: transaction["amount"],
    reverse=True
)
print("sorted list",sorted_list)

txn_fee = [status["amount"] * 0.02 for status in transactions
           if[status["status"] == "SUCCESS"]]
print (txn_fee)
