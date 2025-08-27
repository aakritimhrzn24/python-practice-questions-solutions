# 1. Take user input for name and age and display a greeting.
name = input("Enter your name: ")
age = input("Enter your age: ")
print(f"Hello, {name}! You are {age} years old.\n")

# 2. Ask the user to enter 3 numbers and print their sum.
print("Enter 3 numbers:")
num1 = float(input("Number 1: "))
num2 = float(input("Number 2: "))
num3 = float(input("Number 3: "))
sum_numbers = num1 + num2 + num3
print(f"The sum of the numbers is: {sum_numbers}\n")

# 3. Create a CLI calculator that takes two numbers and an operator as input and prints the result.
print("Simple CLI Calculator")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == '+':
    result = a + b
elif operator == '-':
    result = a - b
elif operator == '*':
    result = a * b
elif operator == '/':
    if b != 0:
        result = a / b
    else:
        result = "Error! Division by zero."
else:
    result = "Invalid operator!"

print(f"Result: {result}\n")

# 4. Ask the user to input a sentence and count the number of words.
sentence = input("Enter a sentence: ")
words = sentence.split()
word_count = len(words)
print(f"Number of words in the sentence: {word_count}\n")

# 5. Take an integer and print its binary, octal, and hexadecimal representation.
num = int(input("Enter an integer: "))
print(f"Binary representation: {bin(num)}")
print(f"Octal representation: {oct(num)}")
print(f"Hexadecimal representation: {hex(num)}")
