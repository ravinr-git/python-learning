def generate_report(transactions):
    successful_transactions = [tx for tx in transactions if tx["status"] == "SUCCESS"]
    failed_transactions = [tx for tx in transactions if tx["status"] == "FAILED"]
    print("Total number of transactions:", len(transactions))
    print("Total number of successful transactions:", len(successful_transactions))
    print("Total number of failed transactions:", len(failed_transactions))
    print("Total amount of successful transactions:", sum(tx["amount"] for tx in successful_transactions))
    print("Total amount of failed transactions:", sum(tx["amount"] for tx in failed_transactions))