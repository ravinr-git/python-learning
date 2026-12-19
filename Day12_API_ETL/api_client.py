import requests
import logging
import time
import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument(
    '--user-id',
    type=int,
    default=1,
    help="User ID for processing"
)
parser.add_argument(
    '--page-size',
    type=int,
    default=3,
    help="To specify maximum records in a page"
)
args = parser.parse_args()
user_id = args.user_id
page_size = args.page_size

if page_size <=0:
    print("\nThe page size should be greater than 0")
    sys.exit(1)

logging.basicConfig(
    filename="logs/api_extraction.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def fetch_page(user_id,page_number,limit):
    url = "https://jsonplaceholder.typicode.com/posts"
    # 1. Define query parameters
    params = {
        "userId": user_id,
        "_page": page_number,
        "_limit": limit
    }
    # 2. Make GET request
    logging.info(f"Fetching page {page_number}")
    response = requests.get(
        url,
        params=params,
        timeout=30
    )
    # 3. Validate HTTP response
    response.raise_for_status()
    page_data = response.json()
    logging.info("Page %s returned %s records", page_number, len(page_data))
    
    # 4. Return parsed JSON
    return page_data

try:
    all_records = []
    page_number = 1
    total_non_empty_pages = 0
    start_time = time.perf_counter()
    print("Processing start time:",start_time)
    logging.info("API extraction started at:%s",start_time)
    while True:
        page_data = fetch_page(user_id, page_number, page_size)
        if not page_data:
            logging.info("No more records available. Stopping pagination.")
            break
        all_records.extend(page_data)
        page_number+=1
        total_non_empty_pages+=1
    end_time = time.perf_counter()
    print("Processing end time:",end_time)
    logging.info("API extraction completed successfully at:%s",end_time)
    record_count=len(all_records)
    print("Total records:", record_count)
    avg_rec_per_page = record_count / total_non_empty_pages if total_non_empty_pages > 0 else 0

    duration = end_time - start_time
    print("The Average records per page is:",avg_rec_per_page)
    logging.info("The Average records per page is %s",avg_rec_per_page)
    print("Extraction duration: %.2f seconds" % duration)
    logging.info("Extraction duration: %.2f seconds", duration)

    logging.info("Total records extracted: %s", record_count)
    print("Record IDs:", [record["id"] for record in all_records])
    print("Total pages:", total_non_empty_pages)
    logging.info("Total pages fetched: %s", total_non_empty_pages)
    logging.info("API extraction completed successfully")

except requests.exceptions.RequestException as e:
    logging.error(f"API request failed: {e}")
