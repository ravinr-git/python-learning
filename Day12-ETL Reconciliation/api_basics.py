import requests

url = "https://jsonplaceholder.typicode.com/posts"
#url = "https://invalid-domain-example-12345.com"
#url = "https://jsonplaceholder.typicode.com/invalid-endpoint"

params = {
    "userId" : 2
}
try:
    response = requests.get(
        url,
        params=params,
        timeout=30
    )
    response.raise_for_status()
    data = response.json()
    print("\n Request URL:",response.url)
    print("\nHTTP Status:",response.status_code)
    print("\nData Type:",type(data))
    print("\nTotal Records:",len(data))

    user_posts = []
    for record in data:
        extracted_record = {
        "userId":record["userId"],
        "id":record["id"],
        "title":record["title"]
        }
        user_posts.append(extracted_record)

    print("\nExtracted records:",len(user_posts))
    print("\n The first 3 records are:\n",user_posts[:3])
    
except requests.exceptions.Timeout as e:
    print(f"Request timed out: {e}")

except requests.exceptions.ConnectionError as e:
    print(f"Unable to connect to server: {e}")

except requests.exceptions.HTTPError as e:
    print(f"HTTP error occurred: {e}")