transactions = [12000, 55000, 23000, 78000, 45000, 95000, 15000]

trxn_gt_50 = [amount for amount in transactions if amount > 50000]
print("Transactions where amount is greater than 50,000",trxn_gt_50)

add_10_txn = [amount + (amount*10//100) for amount in transactions]
print("Transactions after adding 10% to the amount",add_10_txn)

trxn_bl_30 = [amount for amount in transactions if amount < 30000]
print("Transactions where amount is below 30,000",trxn_bl_30)

sqr_txn = [amount*amount for amount in transactions]
print("Square of all the amounts",sqr_txn)