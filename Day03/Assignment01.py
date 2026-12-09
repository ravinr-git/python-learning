transactions = [500, 15000, 55000, 120000, 2500]

print("First transaction is",transactions[0])
print("Last transaction is",transactions[-1])
print("Transaction of 75000 to be added")
transactions.append(75000)
print("Total transaction is",transactions)
transactions.remove(15000)
print("Final transaction list is",transactions)
transactions.sort()
print("Transactions sorted in ascending order",transactions)
print("Total numbers of Transaction is",len(transactions))