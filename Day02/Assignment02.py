transactions = [500, 15000, 55000, 120000, 2500]

for amount in transactions:
    if amount > 100000:
        print("High value")
    elif amount > 50000:
        print("Medium value")
    else:
        print("Normal")