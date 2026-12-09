customer_ids = [101, 102, 103, 101, 104, 102, 105]
unique_cust_id = set(customer_ids)

print("Customer id",type(customer_ids))
print("Customer id",type(unique_cust_id))

print("Unique Customer ids",unique_cust_id)
print("Adding Customer ID 106")
unique_cust_id.add(106)
print("The final set of unique Customer IDs are",unique_cust_id)

print("Removing Customer ID 103")
unique_cust_id.remove(103)

print("Checking whether Customer ID 102 exists in the set")
if 102 in unique_cust_id:
    print("Customer ID 102 exists in the set")
else:
    print("Customer ID 102 not found")