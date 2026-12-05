# Python Decorators example
def announce(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Function {func.__name__} finished successfully!")
        return result
    return wrapper

@announce
def calculate_area(radius):
    pi = 3.14159
    return pi * radius * radius

area = calculate_area(5)
print("Area of circle:", area)
