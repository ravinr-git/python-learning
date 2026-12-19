import argparse

parser = argparse.ArgumentParser()

parser.add_argument('--customer-id',type=int,default=1001)
parser.add_argument('--batch-size',type=int,default=500)

args = parser.parse_args()
print("\nDefault value passed to customer_id is:",parser.get_default('customer_id'))
print("\nValue passed as argument is:",args.customer_id)

print("\nDefault value passed to batch_size is:",parser.get_default('batch_size'))
print("\nValue passed as argument is:",args.batch_size)