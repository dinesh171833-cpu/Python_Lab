a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

maximum = a
if b > maximum:
    maximum = b
if c > maximum:
    maximum = c

minimum = a
if b < minimum:
    minimum = b
if c < minimum:
    minimum = c

print("Maximum:", maximum, "\n")
print("Minimum:", minimum, "\n")
