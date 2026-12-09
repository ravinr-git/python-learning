ai_response = {
    "customer_id": "C001",
    "analysis": {
        "risk_score": 0.25,
        "risk_category": "Low",
        "approved": True
    },
    "recommendations": [
        "Approve loan",
        "Monitor repayment"
    ]
}

print("Customer ID",ai_response["customer_id"])
print("Risk Score",ai_response["analysis"]["risk_score"])
print("Risk Category",ai_response["analysis"]["risk_category"])
print("Loan is Approved or not",ai_response["analysis"]["approved"])
print("The first recommendation is",ai_response["recommendations"][0])

ai_response["recommendations"].append("Review annually")
print("The new recommendations are",ai_response["recommendations"])

ai_response["analysis"]["risk_category"]="Medium"
print("The Category is updated to",ai_response["analysis"]["risk_category"])