raw_transactions = [
    "101,Arun,25000,SUCCESS",
    "102,Meera,75000,FAILED",
    "103,John,12000,SUCCESS",
    "104,Priya,95000,SUCCESS"
]
total_amount=0

ind_txn_list=[
    data.split(",") for data in raw_transactions
]

customer_names=[
    cust_names[1] for cust_names in ind_txn_list
]
print(customer_names)

amount=[
    int(amount[2]) for amount in ind_txn_list
]
print (amount)

succ_txn=[
    trxn for trxn in ind_txn_list
    if(trxn[3]=="SUCCESS")
]

for data in succ_txn:
    print(f"Transaction {data[0]} | "
          f"Customer : {data[1]} | "
          f"Amount : {data[2]} | "
          f"Status : {data[3]} | ")
    total_amount+=int(data[2])

print("The total amount of Successful transaction is",total_amount)