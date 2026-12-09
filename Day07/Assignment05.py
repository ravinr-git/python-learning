transactions = [
    {"id": 101, "amount": "25000"},
    {"id": 102, "amount": "INVALID"},
    {"id": 103, "amount": "45000"},
    {"id": 104, "amount": "-5000"},
    {"id": 105, "amount": "60000"}
]
success_count=0
reject_count=0
success_trxn=[]
rejected_trxn=[]
for transaction in transactions:
    try:
        amount=int(transaction["amount"])
        if(amount <0):
          raise ValueError("Transaction amount cannot be negative")
        else:
            transaction["amount"] = amount
            success_trxn.append(transaction)
            success_count+=1

    except ValueError:
        rejected_trxn.append(transaction)
        print(f"Transaction ID:{transaction["id"]} with Value Error in Amount")
        reject_count+=1

print("Total transactions:", len(transactions))
print(f"Successful transcations are:{success_count}\n")
for txn in success_trxn:
    print("Transcation ID:",txn["id"])
    print("Transaction Amount:",txn["amount"])

print(f"Rejeced transactions are:{reject_count}\n")
for txn in rejected_trxn:
    print("Transcation ID:",txn["id"])
    print("Transaction Amount:",txn["amount"])
