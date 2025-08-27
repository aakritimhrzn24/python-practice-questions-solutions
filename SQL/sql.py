# 59. Connect to SQLite and create a table for employee records

import sqlite3

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    department TEXT
)
""")

print("Table 'employees' created successfully.")

conn.commit()
conn.close()


# 60. Insert employee records into the table

import sqlite3

DB_NAME = "company.db"

def connect_db():
    return sqlite3.connect(DB_NAME)

# Insert employee
def insert_employee(name, age, department):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO employees (name, age, department) VALUES (?, ?, ?)",
                   (name, age, department))
    conn.commit()
    print("Employee inserted successfully.")
    conn.close()

# Update employee
def update_employee(emp_id, name, age, department):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE employees SET name=?, age=?, department=? WHERE id=?",
                   (name, age, department, emp_id))
    conn.commit()
    print("Employee updated successfully.")
    conn.close()

# Delete employee
def delete_employee(emp_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
    conn.commit()
    print("Employee deleted successfully.")
    conn.close()

# Fetch all employees
def fetch_employees():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()

# Example usage
insert_employee("Alice", 28, "HR")
insert_employee("Bob", 35, "IT")

update_employee(1, "Alice Johnson", 29, "HR")

delete_employee(2)

print("Employee Records:")
fetch_employees()
