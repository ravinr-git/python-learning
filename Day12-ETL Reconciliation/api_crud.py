import requests

url = "https://jsonplaceholder.typicode.com/posts"

transaction = {
    "userId": 1,
    "title": "Payment Success",
    "body": "Transaction amount: 25000"
}

try:
    response = requests.post(
        url,
        json=transaction,
        timeout=30
    )
    print("\nCreate a new post using POST:")
    response.raise_for_status()
    print("\nStatus Code for POST:", response.status_code)
    created_post = response.json()
    print("\nResponse of POST:", created_post)
    post_id = created_post["id"]
    post_url = f"{url}/{post_id}"


    print("\nUpdate the title using PATCH:")
    title_upd = {
        "title": "Payment processed"
    }
    response_upd = requests.patch(
        post_url,
        json=title_upd,
        timeout=30
    )
    response_upd.raise_for_status()
    print("\nStatus Code for PATCH:", response_upd.status_code)
    print("\nResponse of PATCH:", response_upd.json())

    print("\nDeleting the post using DELETE")
    response_del = requests.delete(
        post_url,
        timeout=30
    )
    response_del.raise_for_status()
    print("\nStatus Code for DELETE:", response_del.status_code)
    print("\nResponse of DELETE:", response_del.text)

except requests.exceptions.RequestException as e:
    print(f"API request failed: {e}")