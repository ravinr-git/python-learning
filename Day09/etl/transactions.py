test_transactions = [
    {"transaction_id": 101, "name": "Arun", "amount": "25000", "status": "SUCCESS"},
    {"transaction_id": 102, "name": "Meera", "amount": "INVALID", "status": "FAILED"},
    {"transaction_id": 103, "name": "John", "amount": "-5000", "status": "SUCCESS"},
    {"transaction_id": 104, "name": "Priya", "amount": "0", "status": "FAILED"},
    {"transaction_id": 105, "name": "Sam", "amount": "35000", "status": "PENDING"}
]


def validate_transaction(transaction):

    required_fields = ["id", "customer", "amount", "status"]

    # Step 1: Check required fields
    for field in required_fields:
        if field not in transaction:
            return False, transaction, f"Missing required field: {field}"

    # Step 2: Create a copy
    processed_transaction = transaction.copy()

    # Step 3: Convert amount to integer
    try:
        processed_transaction["amount"] = int(processed_transaction["amount"])
    except (ValueError, TypeError):
        return False, transaction, "Amount is not a valid integer"

    # Step 4: Reject negative amounts
    if processed_transaction["amount"] < 0:
        return False, transaction, "Amount cannot be negative"

    # Step 5: Validate status
    if processed_transaction["status"] not in ("SUCCESS", "FAILED","PENDING"):
        return False, transaction, "Invalid transaction status"

    # Step 6: Everything passed
    return True, processed_transaction, None

def process_transactions(transactions):
    successful_transactions = []
    failed_transactions = []
    pending_transactions = []
    rejected_transactions = []

    for transaction in transactions:
        is_valid, processed_transaction, error_message = validate_transaction(transaction)

        if not is_valid:
            rejected_transactions.append((transaction, error_message))

        elif processed_transaction["status"] == "SUCCESS":
            successful_transactions.append(processed_transaction)

        elif processed_transaction["status"] == "FAILED":
            failed_transactions.append(processed_transaction)

        elif processed_transaction["status"] == "PENDING":
            pending_transactions.append(processed_transaction)

    return (
        successful_transactions,
        failed_transactions,
        pending_transactions,
        rejected_transactions
    )