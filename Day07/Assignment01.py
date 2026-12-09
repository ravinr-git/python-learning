amount=0
try :
    amount = int(input("Enter a transaction amount:"))
except ValueError:
    print("Invalid amount value. Please try again with a correct amount.")
else:
    print(f"Valid transaction amount. The amount is {amount}")
finally:
    print("Transaction amount check done.")
    