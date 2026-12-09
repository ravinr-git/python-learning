customer = {
    "id": 101,
    "name": "Arun",
    "balance": 50000
    }
try :
    key = input("Enter the key:")
    print(customer[key])
except KeyError:
    print("No Key Found")
