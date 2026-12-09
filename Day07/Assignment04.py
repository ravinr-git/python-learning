try:
    with open("transactions.csv", "r") as file:
        data = file.read()
        print(data)

except FileNotFoundError:
    print("Transaction file not found.")