"""
Lesson 01: Variables
====================

INTRODUCTION
A variable is a name that points to a value stored in your computer's memory.
Think of it as a labelled box: the label is the name, the content is the value.
In Data Science you use variables constantly: to hold a dataset's name, a
column's average, a model's accuracy, and so on.

KEY CONCEPTS
- Assignment: the "=" sign stores a value in a variable (it is NOT "equals").
- Naming rules: letters, digits and underscores only; cannot start with a digit;
  cannot be a Python keyword (like "if" or "for").
- Naming style (PEP 8): lowercase words separated by underscores (snake_case).
- Python is dynamically typed: you do not declare a type, Python works it out.

SYNTAX
    variable_name = value
"""

# ---------------------------------------------------------------------------
# Example 1: Creating variables
# ---------------------------------------------------------------------------
student_name = "Asha"      # a string (text)
student_age = 21           # an integer (whole number)
average_score = 87.5       # a float (decimal number)
is_enrolled = True         # a boolean (True or False)

print("Example 1")
print(student_name, student_age, average_score, is_enrolled)
# Expected output:
# Asha 21 87.5 True

# ---------------------------------------------------------------------------
# Example 2: Changing a variable's value
# ---------------------------------------------------------------------------
counter = 0
print("\nExample 2")
print("Before:", counter)
counter = counter + 1      # read the old value, add 1, store it back
print("After:", counter)
# Expected output:
# Before: 0
# After: 1

# ---------------------------------------------------------------------------
# Example 3: Multiple assignment
# ---------------------------------------------------------------------------
x, y, z = 1, 2, 3          # three variables in one line
a = b = c = 0              # same value for several variables
print("\nExample 3")
print(x, y, z, a, b, c)
# Expected output:
# 1 2 3 0 0 0

# ---------------------------------------------------------------------------
# Example 4: Swapping two variables (Python makes it easy)
# ---------------------------------------------------------------------------
first, second = "left", "right"
first, second = second, first   # swap without a temporary variable
print("\nExample 4")
print(first, second)
# Expected output:
# right left

# ---------------------------------------------------------------------------
# Example 5: Good vs bad variable names
# ---------------------------------------------------------------------------
# Good: descriptive and snake_case
number_of_rows = 1000
# Bad (works, but unreadable): n = 1000
# Invalid (would cause SyntaxError): 2nd_value = 5   or   my-value = 5
print("\nExample 5")
print("The dataset has", number_of_rows, "rows")
# Expected output:
# The dataset has 1000 rows

# ---------------------------------------------------------------------------
# Example 6 (Real-world, Data Science): Describing a dataset
# ---------------------------------------------------------------------------
dataset_name = "house_prices.csv"
row_count = 1460
column_count = 81
missing_values = 6965
total_cells = row_count * column_count
missing_percent = missing_values / total_cells * 100   # share of empty cells

print("\nExample 6")
print(f"{dataset_name}: {row_count} rows x {column_count} columns")
print(f"Missing cells: {missing_percent:.2f}%")
# Expected output:
# house_prices.csv: 1460 rows x 81 columns
# Missing cells: 5.89%

# ---------------------------------------------------------------------------
# Example 7: Constants (by convention, UPPER_CASE)
# ---------------------------------------------------------------------------
PI = 3.14159               # Python won't stop you changing it; it's a promise
radius = 5
area = PI * radius ** 2
print("\nExample 7")
print("Circle area:", area)
# Expected output:
# Circle area: 78.53975

# ---------------------------------------------------------------------------
# Example 8: Checking a variable's type
# ---------------------------------------------------------------------------
print("\nExample 8")
print(type(student_name))
print(type(average_score))
# Expected output:
# <class 'str'>
# <class 'float'>

"""
PRACTICE EXERCISES
1. Create variables for your name, age and favourite number, then print them.
2. Create two variables, price and quantity, and print the total cost.
3. Swap the values of two variables without using a third variable.
4. Which of these names are invalid and why? total_sales, 3rd_place, my-name,
   _temp, class
5. Store a dataset's number of rows and columns, then print how many cells
   it contains.
6. (Bonus) Create a variable, change it three times and print it each time.
"""

"""
SUMMARY - WHAT I LEARNED
- A variable is a name that refers to a value.
- "=" assigns; it does not mean mathematical equality.
- Use snake_case, descriptive names; avoid keywords and leading digits.
- Python infers the type automatically; use type() to check it.
- Next lesson: the different data types a variable can hold.
"""
