import pandas as pd

transactions = pd.DataFrame({
    "transaction_id": [101, 102, 103, 104],
    "customer_id": ["C001", "C002", "C002", "C003"],
    "amount": [25000, 45000, 55000, 60000]
})

customers = pd.DataFrame({
    "customer_id": ["C001", "C002", "C002", "C003", "C003"],
    "customer_name": ["Arun", "Meera", "Meera", "John", "John"],
    "city": ["Chennai", "Bangalore", "Bangalore", "Mumbai", "Mumbai"]
})

print("Number of records in Transaction:",len(transactions))
print("\nNumber of records in Customer:",len(customers))
print("\nPerforming a left join on customer_id:\n")
left_join = pd.merge(
    customers,
    transactions,
    on="customer_id",
    how="left"
)
print("\nAfter left join\n",left_join,"\nRecord count:",len(left_join))

print("\nIdentifying all duplicates in Customer dataframe:\n")
Customer_duplicates = customers[
    customers.duplicated(
        subset = ["customer_id"],
        keep=False
    )
]
print(Customer_duplicates)

print("\nFunctionality of many-to-one:\n")
join_result = pd.merge(
    customers,
    transactions,
    on="customer_id",
    how="left",
    validate="many_to_one"
)
print(join_result)
