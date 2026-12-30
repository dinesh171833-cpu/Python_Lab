# Find the factorial of a number, with and without recursion

def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Without recursion:", factorial_iterative(num))
    print("With recursion:", factorial_recursive(num))
    print("My roll number 25331A05K7")
