
def calculate_transaction_totals(transactions):
    total = 0

    for transaction in transactions:
        total += transaction["amount"]

    return total


def generate_report(
    successful_transactions,
    failed_transactions,
    pending_transactions,
    rejected_transactions
):
    # Calculate transaction counts
    successful_count = len(successful_transactions)
    failed_count = len(failed_transactions)
    pending_count = len(pending_transactions)
    rejected_count = len(rejected_transactions)
    

    # Calculate transaction amounts
    successful_amount = calculate_transaction_totals(successful_transactions)
    failed_amount = calculate_transaction_totals(failed_transactions)
    pending_amount = calculate_transaction_totals(pending_transactions)

    # Calculate total input records
    total_transactions = (
        successful_count
        + failed_count
        + pending_count
        + rejected_count
    )

    # Build the report
    report = {
        "total_transactions": total_transactions,
        "successful_count": successful_count,
        "failed_count": failed_count,
        "pending_count": pending_count,
        "rejected_count": rejected_count,
        "successful_amount": successful_amount,
        "failed_amount": failed_amount,
        "pending_amount": pending_amount
    }

    return report
