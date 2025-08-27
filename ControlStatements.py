# 11. Print multiplication table of a number using a for loop.
num = int(input("Enter a number to print its multiplication table: "))
print(f"Multiplication table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
print()

# 12. Print first 10 Fibonacci numbers using a while loop.
print("First 10 Fibonacci numbers:")
a, b = 0, 1
count = 0
while count < 10:
    print(a, end=' ')
    a, b = b, a + b
    count += 1
print("\n")

# 13. Find factorial of a number using a loop.
n = int(input("Enter a number to find its factorial: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial of {n} is {factorial}\n")

# 14. Print a pyramid pattern of stars using nested loops.
rows = int(input("Enter number of rows for pyramid pattern: "))
for i in range(1, rows + 1):
    print(' ' * (rows - i) + '*' * (2 * i - 1))
print()

# 15. Break the loop when number 5 is entered.
print("Enter numbers (loop breaks if you enter 5):")
while True:
    val = int(input())
    if val == 5:
        print("Number 5 entered, breaking the loop.")
        break
    else:
        print(f"You entered: {val}")
print()

# 16. Continue printing numbers from 1 to 10 but skip multiples of 3.
print("Numbers from 1 to 10 skipping multiples of 3:")
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=' ')
print("\n")

# 17. Print all prime numbers between 1 and 50.
print("Prime numbers between 1 and 50:")
for num in range(2, 51):
    is_prime = True
    for j in range(2, int(num**0.5) + 1):
        if num % j == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=' ')
print("\n")

# 18. Grading system using if-elif-else.
score = float(input("Enter the score (0-100): "))
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'
print(f"Grade: {grade}\n")

# 19. Simple login system with 3 login attempts.
correct_username = "user123"
correct_password = "pass123"
attempts = 3

while attempts > 0:
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break
    else:
        attempts -= 1
        print(f"Incorrect credentials. Attempts left: {attempts}")
else:
    print("Login failed after 3 attempts.\n")

# 20. Number guessing game.
import random
number_to_guess = random.randint(1, 20)
print("Guess the number between 1 and 20:")

while True:
    guess = int(input("Your guess: "))
    if guess == number_to_guess:
        print("Congratulations! You guessed it right.")
        break
    elif guess < number_to_guess:
        print("Too low, try again.")
    else:
        print("Too high, try again.")