try:
    account_balance=int(input("Enter your account balance :"))
    withdrawal_amount=int(input("Enter the withdrawal amount :"))
    if withdrawal_amount <= 0:
        raise ValueError("Withdrawal amount is 0 or negative")
    elif withdrawal_amount > account_balance:
        raise ValueError("Withdrawal amount exceeds the account balance")
    else:
        remaining_balance=account_balance-withdrawal_amount
        print(f"Your account balance is now:{remaining_balance}")
except ValueError as e:
    print("Error:",e)