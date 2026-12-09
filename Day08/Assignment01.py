transactions = [
    "101,Arun,25000,SUCCESS",
    "102,Meera,45000,FAILED",
    "103,John,60000,SUCCESS"
]
try:
    with open("transactions.txt","w") as write_file:
        for row in transactions:
            write_file.write(row + "\n")
    print("Data written to transactions.txt file successfully.")

    with open("transactions.txt","r") as read_file:
        content = read_file.read()
    print(content)
except FileNotFoundError:
    print("File not found. Please check the file path.")