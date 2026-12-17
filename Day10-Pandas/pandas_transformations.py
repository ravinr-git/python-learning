import pandas as pd

transactions = {
    "transaction_id": [101, 102, 103, 104, 105, 106,107],
    "customer": ["Arun", "Meera", "John", "Priya", "Sam", "David", "Kiran"],
    "amount": [25000, 49999, 50000, 74999, 75000, 95000,float("nan")],
    "status_code": ["S", "F", "S", "S", "P", "F","S"],
    "city": ["Chennai", "Bangalore", "Chennai", "Mumbai", "Bangalore", "Mumbai","Chennai"]
}

df = pd.DataFrame(transactions)
#df["amount"] = df["amount"].fillna(0)

print("Create a processing fee column calculating 2% of transaction amounts:")
df["processing_fee"] = df["amount"] * 0.02
print(df)

print("\nCreate a final_amount column by adding fee to the original amount:")
df["final_amount"] = df["amount"] + df["processing_fee"]
print(df)

'''print("\nCreate a transaction category column:")
def categorize_transaction(amount):
    if amount < 25000:
        return "LOW"
    elif amount > 25000 and amount <=49999:
        return "REGULAR"
    elif amount >=50000 and amount <=74999:
        return "HIGH VALUE"
    else :
        return "PREMIUM"
df["transaction_category"] = df["amount"].apply(categorize_transaction)
print(df)'''

df["transaction_category"] = pd.cut(
    df["amount"],
    bins =[-float("inf"),25000,50000,75000,float("inf")],
    labels =["LOW","REGULAR","HIGH VALUE","PREMIUM"],
    right = False
)
print(df[["amount", "transaction_category"]])
print(df["transaction_category"].value_counts())

print("\nConvert status_code into SUCCESS, FAILED and PENDING using map()")
status_mapping = {"S" : "SUCCESS", "F" : "FAILED", "P" : "PENDING"}
df["status_description"] = df["status_code"].map(status_mapping)
print(df)

print("\nSort transaction by amount in descending order")
df = df.sort_values(by="amount", ascending = False)
print(df)

print("\nRename customer to customer_name and amount to transaction_amount")
df = df.rename(columns = {
    "customer" : "customer_name",
    "amount" : "transaction_amount"
})

print("\nNew column is_high_value containing True or False")
df["is_high_value"] = df["transaction_amount"] >=50000 
print(df)


print("\nDisplay customer, transaction_amount, processing_fee and transaction_category")
print(df[["customer_name","transaction_amount","processing_fee","transaction_category"]])