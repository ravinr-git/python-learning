import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

updated_data = {
    "title": "Learning REST APIs with Python"
}

try:
    response = requests.patch(
        url,
        json=updated_data,
        timeout=30
    )

    response.raise_for_status()

    print("Status Code:", response.status_code)
    print("Updated Record:", response.json())

except requests.exceptions.RequestException as e:
    print(f"API request failed: {e}")