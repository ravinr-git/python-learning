customer = {
    "name": "Ravin",
    "age": 35,
    "account_type": "Savings",
    "balance": 50000
}

print("Customer Name is:",customer["name"])
print("Customer Account balance is:",customer["balance"])
customer["city"] = "Bangalore"
print("Customer detail now becomes",customer)
customer["balance"]=75000
print("Customer balance is",customer["balance"])
print("Print all Customer keys",customer.keys())
print("Print all Customer values",customer.values())