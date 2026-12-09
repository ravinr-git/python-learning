transactions = [100, 200, 300, 400, 500, 600, 700]

print("First three transactions",transactions[:3])
print("Last three transactions",transactions[-3:])
print("Transaction from index 2 to index 5",transactions[2:6])
transactions.reverse()
print("The list in reverse order",transactions)