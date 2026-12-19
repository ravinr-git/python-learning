def test(*args, **kwargs):
    print(args[1])
    print(kwargs)

test(100, 200, 300, status="SUCCESS")