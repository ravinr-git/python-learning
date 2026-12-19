
def log_execution(func):

    def wrapper(*args, **kwargs):

        print("Starting ETL Process")

        # Execute the original function and capture its return value
        result = func(*args, **kwargs)

        print("ETL Process completed")

        # Pass the original function's return value back to the caller
        return result

    # Return the wrapper function itself
    return wrapper


@log_execution
def extract_transactions(source, batch_size):
    print(f"Extracting from {source}, batch size: {batch_size}")
    return 100


@log_execution
def transform_transactions(record_count, status):
    print(f"Record count is: {record_count}")
    print(f"Transaction status is: {status}")
    return "Transformation successful"


# Execute extraction
result = extract_transactions("transactions.csv", 500)
print("Records extracted:", result)

print("-" * 40)

# Execute transformation
result = transform_transactions(100, "SUCCESS")
print("Transformation result:", result)
