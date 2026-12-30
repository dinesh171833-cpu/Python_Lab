# Display the Fibonacci series using iteration and recursion

def fibonacci_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()


def fibonacci_recursive(n):
    # returns the nth term, counting from 0
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


terms = int(input("Enter the number of terms: "))

if terms <= 0:
    print("Please enter a positive number")
else:
    print("Using iteration:")
    fibonacci_iterative(terms)

    print("Using recursion:")
    for i in range(terms):
        print(fibonacci_recursive(i), end=" ")
    print()
    print("My roll number 25331A05K7")
