def check_loan_eligibility(credit_score,annual_income):
    if credit_score >= 750 and annual_income >=500000:
        return True
    else:
        return False

rahul_check=check_loan_eligibility(500,1000000)
john_check=check_loan_eligibility(750,500000)
amin_check=check_loan_eligibility(800,400000)

if rahul_check:
    print("Rahul, your loan is approved")
else:
    print("Rahul, your loan is rejected")

if john_check:
    print("John, your loan is approved")
else:
    print("John, your loan is rejected")

if amin_check:
    print("Amin, your loan is approved")
else:
    print("Amin, your loan is rejected")