def checkPrime(n):                 # without recursion
    if n < 2:
        return 0
    for i in range(2, n-1):
        if n % i == 0:
            return 0
    return 1

def checkPrimeRec(n, i=2):         # with recursion
    if n < 2:
        return 0
    if i >= n-1:
        return 1
    if n % i == 0:
        return 0
    return checkPrimeRec(n, i+1)

n = int(input("enter a number: "))
print("Without recursion:", "prime" if checkPrime(n) else "not prime")
print("With recursion:", "prime" if checkPrimeRec(n) else "not prime")
print("My roll number 25331A05K7")
