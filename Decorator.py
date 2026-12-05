def show_info(func):
    def wrapper(*args, **kwargs):
        print("Before calling the function")
        result = func(*args, **kwargs)
        print("After calling the function")
        return result
    return wrapper

@show_info
def Square(m):
    print("Square of", m, "is:", m * m)

n=int(input("Enter a number:"))
Square(n)