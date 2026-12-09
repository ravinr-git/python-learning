import csv
total_amount = 0
success_transactions = 0
failed_transactions = 0
failed_transactions_list=[]
success_transactions_list=[]
with open("transactions.csv","r") as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for row in csv_reader:
        if row["status"] == "SUCCESS":
            total_amount += int(row["amount"])
            success_transactions += 1
            success_transactions_list.append(row)
        else:
            failed_transactions += 1
            failed_transactions_list.append(row)
print(f"Total amount of successful transactions: {total_amount}")
print(f"Number of failed transactions: {failed_transactions}")
print(f"List of successful transactions:\n {success_transactions_list}")
print(f"List of failed transactions:\n {failed_transactions_list}")