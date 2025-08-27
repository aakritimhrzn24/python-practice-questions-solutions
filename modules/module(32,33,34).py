# 32. Use the math module to calculate the square root, sin, and log of a number.

import math

num = 16
print(f"Square root of {num}:", math.sqrt(num))

angle = math.pi / 2  # 90 degrees in radians
print(f"Sin of 90 degrees:", math.sin(angle))

val = 10
print(f"Logarithm (base e) of {val}:", math.log(val))

# 33. Use the random module to simulate dice rolls.

import random

def roll_dice():
    return random.randint(1, 6)

print("Rolling dice 5 times:")
for _ in range(5):
    print(roll_dice())
    
    
# 34. Use the datetime module to calculate days between two dates.
from datetime import datetime

date_format = "%Y-%m-%d"
date1 = datetime.strptime("2025-08-01", date_format)
date2 = datetime.strptime("2025-08-10", date_format)

difference = date2 - date1
print(f"Days between {date1.date()} and {date2.date()}: {difference.days} days")
