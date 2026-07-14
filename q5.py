def fibonacci(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1
print("Fibonacci series using for loop:")
for num in fibonacci(10):
 print(num, end=" ")
print("\n")
fib = fibonacci(10)
print("First 4 values using next():")
print(next(fib))
print(next(fib))
print(next(fib))
print(next(fib))