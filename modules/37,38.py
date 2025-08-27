# 37. Use the os module to list all files in a directory.
import os

path = '.'  # current directory
files = os.listdir(path)

print("Files and directories in", path)
for f in files:
    print(f)


# 38. Use the sys module to accept command-line arguments and print them.

import sys

print("Script name:", sys.argv[0])
print("Arguments passed:")

for i, arg in enumerate(sys.argv[1:], start=1):
    print(f"Argument {i}: {arg}")
