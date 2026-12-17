def calculate_total(amounts):
    return sum(amounts)

def get_successful_transactions(records):
    return [row for row in records if row["status"] == "SUCCESS"]

print("Transactions module loaded")

if __name__ == "__main__":
    print("Transactions module executed directly")