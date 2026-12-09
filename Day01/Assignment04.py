response = {
    "customer": "Ravin",
    "confidence": 0.92,
    "approved": True,
    "reasons": ["Good credit score", "Stable income"]
}

print("data type is",type(response))
print("Customer's name :",response["customer"].upper())
print("Confidence percentage:",response["confidence"]*100,"%")
print("Second reason",response["reasons"][1])
if response["approved"] is True :
    print("Loan Approved")
else :
    print("Loan Rejected")