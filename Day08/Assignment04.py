import json

customer = {
    "customer_id" : 101,
    "customer_name" : "Arun",
    "account_type" : "Savings",
    "balance" : 85000,
    "active" : True,
    "transactions" : [
        {"ID": 1001, "amount": 25000, "status": "SUCCESS"},
        {"ID": 1002, "amount": 15000, "status": "FAILED"},
        {"ID": 1003, "amount": 45000, "status": "SUCCESS"}
    ]
}
with open("customer.json", "w") as jsonfile:
        json.dump(customer, jsonfile, indent=4)
total_amount = 0
with open("customer.json","r") as jsonfile:
        data = json.load(jsonfile)
        print("Customer Name:", data["customer_name"])
        print("Account Balance:", data["balance"])
        print("Number of Transactions:", len(data["transactions"]))
        print(f"Transaction Details:")
        for transaction in data["transactions"]:
                print(f"ID : {transaction["ID"]},Amount : {transaction["amount"]}, status : {transaction["status"]}")
                total_amount += transaction["amount"]
        print("Total Transaction Amount:", total_amount)
        print("Total Successful Transaction Amount:", 
              sum(transaction["amount"] for transaction in data["transactions"] 
                  if transaction["status"] == "SUCCESS"))
        print("Total Failed Transaction Amount:",
              sum(transaction["amount"] for transaction in data["transactions"] 
                  if transaction["status"] == "FAILED"))