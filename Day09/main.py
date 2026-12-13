import csv
import os
from pathlib import Path
import etl.transactions as transactions
import etl.reports as reports

if __name__ == "__main__":

    BASE_DIR = Path(__file__).resolve().parent
    CSV_FILE = BASE_DIR / "transactions.csv"

    with open(CSV_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        transactions_data = list(reader)

    successful, failed, pending, rejected = transactions.process_transactions(transactions_data)
    report = reports.generate_report(successful, failed, pending, rejected)
    print(report)