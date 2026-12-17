import ModulePractice.transactions as mp
import ModulePractice.report as rp
transactions = [
    {"id": 101, "customer": "Arun", "amount": 25000, "status": "SUCCESS"},
    {"id": 102, "customer": "Meera", "amount": 45000, "status": "FAILED"},
    {"id": 103, "customer": "John", "amount": 60000, "status": "SUCCESS"},
    {"id": 104, "customer": "Priya", "amount": 95000, "status": "SUCCESS"}
]

successful_transactions = mp.get_successful_transactions(transactions)
total_amount = mp.calculate_total([tx["amount"] for tx in successful_transactions])

print("Total amount of successful transactions:", total_amount)
rp.generate_report(transactions)
print("Total amount of successful transactions:", total_amount)
rp.generate_report(transactions)
