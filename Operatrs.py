# 6. Check if a number is even or odd using modulo operator.
num = int(input("Enter a number to check even or odd: "))
if num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")

print()

# 7. Take a number and raise it to a power using ** operator.
base = float(input("Enter the base number: "))
exponent = float(input("Enter the exponent: "))
power = base ** exponent
print(f"{base} raised to the power {exponent} is {power}\n")

# 8. Use logical operators to check if a number is between 10 and 100.
number = float(input("Enter a number to check if it's between 10 and 100: "))
if 10 < number < 100:
    print(f"{number} is between 10 and 100.")
else:
    print(f"{number} is NOT between 10 and 100.")

print()

# 9. Demonstrate the difference between 'is' and '=='.
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(f"a == b: {a == b}")   # True, values are equal
print(f"a is b: {a is b}")   # True, both point to the same object

print(f"a == c: {a == c}")   # True, values are equal
print(f"a is c: {a is c}")   # False, different objects in memory

print()

# 10. Take three numbers and print the largest using conditional and comparison operators.
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))

if (x >= y) and (x >= z):
    largest = x
elif (y >= x) and (y >= z):
    largest = y
else:
    largest = z

print(f"The largest number is: {largest}")