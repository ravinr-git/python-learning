transactions = [500, 15000, 55000, 120000, 2500]
count=0
for amounts in transactions:
    if amounts > 50000:
        count+=1

print("Number of suspicious transcation is ",count)