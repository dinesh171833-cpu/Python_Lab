base = int(input("Enter the base: "))
exp = int(input("Enter the exponent (0 or more): "))

result = 1
for i in range(exp):
    result = result * base

print(base, "to the power", exp, "is", result, "\n")
