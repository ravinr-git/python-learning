import csv

success_transactions = []
failed_transactions = []
with open("transactions.csv", "r", newline="") as csvfile:
    transaction_reader = csv.DictReader(csvfile)
    for row in transaction_reader:
        if row["status"] == "SUCCESS":
            success_transactions.append(row)
        else:
            failed_transactions.append(row)
print(f"List of successful transactions: successful_transactions.csv")
with open("successful_transactions.csv","w",newline="") as csvfile:
    fieldnames = transaction_reader.fieldnames
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(success_transactions)
print(f"List of failed transactions: failed_transactions.csv")
with open("failed_transactions.csv","w",newline="") as csvfile:
    fieldnames = transaction_reader.fieldnames
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(failed_transactions)