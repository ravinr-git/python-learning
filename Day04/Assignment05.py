def process_ai_response(ai_response):
    print("CustomerID is",ai_response["customer_id"])
    confidence=ai_response["confidence"] * 100
    print("Confidence Score is",confidence)

    if ai_response["approved"]:
        decision="Approved"
        print("The application is approved")
    else:
        decision="Rejected"
        print("The application is rejected")

    return {"Customer ID":ai_response["customer_id"],"Confidence":confidence,"Decision":decision}

ai_output = process_ai_response(ai_response = {
    "customer_id": "C001",
    "confidence": 0.92,
    "approved": False,
    "recommendations": [
        "Approve loan",
        "Monitor repayment"
    ]
})

print(ai_output)