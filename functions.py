# 21. Function to check if a number is a palindrome.
def is_palindrome_number(num):
    return str(num) == str(num)[::-1]

print(is_palindrome_number(121))  # True
print(is_palindrome_number(123))  # False
print()

# 22. Function to reverse a string.
def reverse_string(s):
    return s[::-1]

print(reverse_string("hello"))  # "olleh"
print()

# 23. Calculator functions for add, subtract, multiply, divide.
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

print(add(5, 3))        # 8
print(subtract(5, 3))   # 2
print(multiply(5, 3))   # 15
print(divide(5, 0))     # Error! Division by zero.
print()

# 24. Function that takes a list and returns max and min.
def max_and_min(lst):
    return max(lst), min(lst)

print(max_and_min([3, 7, 2, 9, 4]))  # (9, 2)
print()

# 25. Recursive function to calculate factorial.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
print()

# 26. Function to count vowels in a string.
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

print(count_vowels("Hello World"))  # 3
print()

# 27. Function to calculate GCD of two numbers.
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

print(gcd(54, 24))  # 6
print()

# 28. Function that returns True if a string is a valid email.
import re
def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

print(is_valid_email("test@example.com"))   # True
print(is_valid_email("invalid-email@"))     # False
print()

# 29. Lambda function to square a number.
square = lambda x: x ** 2
print(square(6))  # 36
print()

# 30. Function demonstrating *args and **kwargs.
def flexible_function(*args, **kwargs):
    print("Positional arguments (args):", args)
    print("Keyword arguments (kwargs):", kwargs)

flexible_function(1, 2, 3, name="Alice", age=30)