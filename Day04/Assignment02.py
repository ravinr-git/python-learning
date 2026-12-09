def calculate_balance(opening_balance, deposit, withdrawal):
    print("Your opening balance is",opening_balance)
    print("Amount to Deposit is",deposit)
    print("Amount for withdrawal is",withdrawal)

    final_balance=opening_balance + deposit - withdrawal
    return final_balance

print("Your final balance is",calculate_balance(50000, 10000, 5000))