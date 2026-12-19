import csv

def read_transactions():
    with open("transactions.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            yield row

result = read_transactions()
'''total_amount = 0
success_rec_count = 0
print("\nSuccessful transactions are:\n")
for number in result:
    if number["status"]=="SUCCESS":
        print(number)
        total_amount += int(number["amount"])
        success_rec_count += 1
print("\nTotal amount of successful transactions is:",total_amount)
print("\nTotal number of successful transaction is:",success_rec_count) '''

for transaction in result:
    print(transaction["transaction_id"])

print("Processing again:")

for transaction in result:
    print(transaction["transaction_id"])