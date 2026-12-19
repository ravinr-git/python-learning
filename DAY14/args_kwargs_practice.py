def process_transactions(*args,**kwargs):
    total = 0
    for data in args:
        total += int(data)
    total_transactions = len(args)
    average = total / total_transactions
    print(kwargs)
    print(total,average)

process_transactions(
    10000, 20000, 30000,
    source="payments.csv",
    status="FAILED",
    batch_size=100
)

