import requests

url = "https://jsonplaceholder.typicode.com/posts"

transaction = {
    "userId": 1,
    "title": "Payment processed",
    "body": "Transaction amount: 25000"
}

try:
    response = requests.post(
        url,
        json=transaction,
        timeout=30
    )

    response.raise_for_status()

    print("\nStatus Code:", response.status_code)
    print("\nResponse:", response.json())


    print("\nRequest payload:", response.request.body)
    print("\nResponse payload:", response.json())

except requests.exceptions.RequestException as e:
    print(f"API request failed: {e}")