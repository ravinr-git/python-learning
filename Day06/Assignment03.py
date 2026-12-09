transaction = "  101,Arun,25000,SUCCESS  "

clean_txn = transaction.strip()

transaction_data = clean_txn.split(",")
txn_id = transaction_data[0]
txn_name = transaction_data[1]
txn_amt = transaction_data[2]
txn_status = transaction_data[3]

print("Transaction ID: ", txn_id)
print("Customer Name: ", txn_name)
print("Amount: ", int(txn_amt))
print("Status: ", txn_status)

print (f"The transaction ID is {txn_id} for the customer {txn_name}with amount {txn_amt} and transaction status {txn_status}")
