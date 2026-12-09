customers = [
    {"name": "Arun", "balance": 50000},
    {"name": "Meera", "balance": 85000},
    {"name": "John", "balance": 30000},
    {"name": "Priya", "balance": 95000}
]

sorted_customers_asc = sorted(
    customers,
    key=lambda customer: customer["balance"]
)
print("Customers sorted based on balance in ascending order",sorted_customers_asc)
sorted_customers_desc = sorted(
    customers,
    key=lambda customer: customer["balance"],
    reverse=True
)
print("Customers sorted based on balance in descending order",sorted_customers_desc)

sorted_customers_by_name = sorted(
    customers,
    key=lambda customer: customer["name"],
)
print("Customers sorted alphabetically by name",sorted_customers_by_name)