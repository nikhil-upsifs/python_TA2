def double_result(func):
    def wrapper(a, b):
        return 2 * func(a, b)
    return wrapper

@double_result
def add(a, b):
    return a + b

print("Result:", add(10, 20))
