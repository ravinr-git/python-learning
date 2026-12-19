from functools import wraps

def log_execution(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        result = func(*args,**kwargs)
        return result
    return wrapper

@log_execution
def extract_transaction(source,batch_size):
    '''Extract transaction records from source.'''
    print("Extracting from source",source)
    return batch_size

@log_execution
def transform_transaction(source,batch_size):
    '''Transform extracted transaction records.'''
    print("Transforming Extracted data",source)
    return batch_size

print(extract_transaction.__name__)
print(extract_transaction.__doc__)
print(transform_transaction.__wrapped__)

print(transform_transaction.__name__)
print(transform_transaction.__doc__)
#print(transform_transaction.__wrapped__)