import math

def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(char in vowels for char in s)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def max_in_list(lst):
    return max(lst)

def min_in_list(lst):
    return min(lst)


import utils

print(utils.count_vowels("Hello World"))   
print(utils.factorial(5))                   
print(utils.max_in_list([1, 2, 3, 4]))     