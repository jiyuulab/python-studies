# Python Generators demonstration
def fibonacci(limit):
    a, b = 0, 1
    count = 0
    while count < limit:
        yield a
        a, b = b, a + b
        count += 1

print("First 10 Fibonacci numbers:")
for num in fibonacci(10):
    print(num, end=" ")
print()
