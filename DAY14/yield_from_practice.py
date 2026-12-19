def morning_transactions():
    yield 101
    yield 102

def evening_transactions():
    yield 103
    yield 104

def all_transactions():
    yield from morning_transactions()
    yield from evening_transactions()

for number in all_transactions():
    print(number)