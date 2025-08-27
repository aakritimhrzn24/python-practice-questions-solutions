import json
import csv
from datetime import datetime

# 39. Read a text file and print its content.
def read_file(filename):
    with open(filename, 'r') as f:
        content = f.read()
    print(content)
    
    # 39
read_file('example.txt')

# 40. Count number of lines, words, and characters in a file.
def count_file_stats(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    num_lines = len(lines)
    num_words = sum(len(line.split()) for line in lines)
    num_chars = sum(len(line) for line in lines)
    print(f"Lines: {num_lines}, Words: {num_words}, Characters: {num_chars}")
    # 40
count_file_stats('example.txt')

# 41. Copy content from one file to another.
def copy_file(src, dest):
    with open(src, 'r') as f_src, open(dest, 'w') as f_dest:
        content = f_src.read()
        f_dest.write(content)
        # 41
copy_file('example.txt', 'copy.txt')

# 42. Append a line of text to an existing file.
def append_line(filename, line):
    with open(filename, 'a') as f:
        f.write(line + '\n')
        # 42
append_line('example.txt', 'This is a new line.')

# 43. Write user input to a file and then read it.
def write_and_read():
    text = input("Enter some text to save to file: ")
    filename = "user_input.txt"
    with open(filename, 'w') as f:
        f.write(text)
    print(f"Content saved to {filename}. Now reading it back:")
    read_file(filename)
    
# 43
write_and_read()

# 44. Store student records in a file and retrieve them.
def store_students(students, filename='students.txt'):
    with open(filename, 'w') as f:
        for s in students:
            f.write(f"{s['id']},{s['name']},{s['grade']}\n")

def retrieve_students(filename='students.txt'):
    students = []
    with open(filename, 'r') as f:
        for line in f:
            id_, name, grade = line.strip().split(',')
            students.append({'id': id_, 'name': name, 'grade': grade})
    return students
# 44
students_list = [
    {'id': '1', 'name': 'Alice', 'grade': 'A'},
    {'id': '2', 'name': 'Bob', 'grade': 'B'}
]
store_students(students_list)
print("Retrieved students:", retrieve_students())

# 45. Simple log system writing timestamped logs to a file.
def write_log(message, filename='log.txt'):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(filename, 'a') as f:
        f.write(f"[{timestamp}] {message}\n")
        # 45
write_log("Program started")
write_log("Performed an action")


# 46. Search for a word in a file and return line number(s).
def search_word(filename, word):
    lines_found = []
    with open(filename, 'r') as f:
        for i, line in enumerate(f, start=1):
            if word in line:
                lines_found.append(i)
    return lines_found
# 46
found_lines = search_word('example.txt', 'hello')
print("Word found in lines:", found_lines)

# 47. Read a CSV file and print its content.
def read_csv(filename):
    with open(filename, newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            print(row)
            # 47
read_csv('data.csv')

# 48. Save a dictionary as JSON and read it back.
def save_dict_json(d, filename='data.json'):
    with open(filename, 'w') as f:
        json.dump(d, f, indent=4)

def read_dict_json(filename='data.json'):
    with open(filename, 'r') as f:
        data = json.load(f)
    return data

# 48
sample_dict = {'name': 'Alice', 'age': 25, 'city': 'New York'}
save_dict_json(sample_dict)
print("JSON data read back:", read_dict_json())




















