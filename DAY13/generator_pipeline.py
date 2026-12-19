import csv

def extract_transactions():
    with open("transactions.csv","r",newline="",encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            yield row

def transform_transactions(records):
    for record in records:
        amount =  int(record["amount"])
        transaction_fee = amount * 2/100
        record["amount"] = amount
        record["fee"] = transaction_fee
        #record["amount"] = amount + transaction_fee
        yield record

def filter_transactions(records):
    for record in records:
        if record["status"] == "SUCCESS":
            yield record

extracted = extract_transactions()

transformed = transform_transactions(extracted)

successful = filter_transactions(transformed)

transaction_count = 0
transaction_amount = 0
transaction_fees = 0
for successful_records in successful:
    transaction_count += 1
    transaction_amount += successful_records["amount"]
    transaction_fees += successful_records["fee"]

print("\nSuccessful transactions:",transaction_count)
print("\nTotal transaction amount:",transaction_amount)
print("\nTotal transaction fees:",transaction_fees)