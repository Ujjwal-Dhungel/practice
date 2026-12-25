"""
Lesson 07: Tuples
=================

INTRODUCTION
A tuple is like a list that cannot be changed after creation (immutable).
Use tuples for fixed groups of related values: coordinates, RGB colours, or
a (rows, columns) shape. You will meet tuples constantly in Data Science,
for example the shape of an array or a DataFrame is a tuple.

KEY CONCEPTS
- Written with round brackets: (1, 2, 3).
- Ordered and indexable like lists, but cannot be modified.
- A one-item tuple needs a trailing comma: (5,).
- Unpacking: a, b = (1, 2).
- Faster and safer than lists when data should not change.

SYNTAX
    point = (3, 4)
    x, y = point
"""

# ---------------------------------------------------------------------------
# Example 1: Creating and accessing
# ---------------------------------------------------------------------------
coordinates = (10.5, 20.3)
print("Example 1")
print(coordinates[0], coordinates[1], len(coordinates))
# Expected output:
# 10.5 20.3 2

# ---------------------------------------------------------------------------
# Example 2: Tuples are immutable
# ---------------------------------------------------------------------------
days = ("Mon", "Tue", "Wed")
print("\nExample 2")
try:
    days[0] = "Sun"                  # not allowed
except TypeError as error:
    print("Error:", error)
# Expected output:
# Error: 'tuple' object does not support item assignment

# ---------------------------------------------------------------------------
# Example 3: Unpacking
# ---------------------------------------------------------------------------
student = ("Asha", 21, "Delhi")
name, age, city = student            # assign each item to a variable
print("\nExample 3")
print(name, age, city)
# Expected output:
# Asha 21 Delhi

# ---------------------------------------------------------------------------
# Example 4: Single-item tuple and the comma rule
# ---------------------------------------------------------------------------
not_a_tuple = (5)
real_tuple = (5,)
print("\nExample 4")
print(type(not_a_tuple).__name__, type(real_tuple).__name__)
# Expected output:
# int tuple

# ---------------------------------------------------------------------------
# Example 5: Tuple methods and operations
# ---------------------------------------------------------------------------
grades = (90, 80, 90, 70)
print("\nExample 5")
print(grades.count(90))        # how many 90s
print(grades.index(80))        # position of first 80
print(grades + (100,))         # joining makes a NEW tuple
print(90 in grades)
# Expected output:
# 2
# 1
# (90, 80, 90, 70, 100)
# True

# ---------------------------------------------------------------------------
# Example 6: Returning several values from a function
# ---------------------------------------------------------------------------


def min_max(values):
    """Return the smallest and largest value as a tuple."""
    return min(values), max(values)


lowest, highest = min_max([4, 9, 1, 7])
print("\nExample 6")
print(lowest, highest)
# Expected output:
# 1 9

# ---------------------------------------------------------------------------
# Example 7: Extended unpacking with *
# ---------------------------------------------------------------------------
first, *middle, last = (1, 2, 3, 4, 5)
print("\nExample 7")
print(first, middle, last)
# Expected output:
# 1 [2, 3, 4] 5

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Dataset shape and records
# ---------------------------------------------------------------------------
dataset_shape = (1460, 81)                 # (rows, columns) like pandas
rows, columns = dataset_shape
records = [("Asha", 85), ("Ravi", 92)]     # list of tuples = simple table
print("\nExample 8")
print(f"Rows: {rows}, Columns: {columns}")
for student_name, mark in records:
    print(student_name, mark)
# Expected output:
# Rows: 1460, Columns: 81
# Asha 85
# Ravi 92

# ---------------------------------------------------------------------------
# Example 9: Tuples as dictionary keys (lists cannot be)
# ---------------------------------------------------------------------------
city_temps = {("Delhi", "Jan"): 14, ("Delhi", "Jun"): 38}
print("\nExample 9")
print(city_temps[("Delhi", "Jun")])
# Expected output:
# 38

# ---------------------------------------------------------------------------
# Example 10: Converting between tuple and list
# ---------------------------------------------------------------------------
fixed = (3, 1, 2)
editable = list(fixed)
editable.sort()
print("\nExample 10")
print(tuple(editable))
# Expected output:
# (1, 2, 3)

"""
PRACTICE EXERCISES
1. Create a tuple of your 3 favourite foods and print the second one.
2. Unpack (100, 200, 300) into three variables and print their sum.
3. Try to change a tuple item and catch the error with try/except.
4. Write a function returning both the sum and average of a list as a tuple.
5. Create a one-item tuple and confirm its type.
6. Swap two variables using tuple unpacking.
7. (Bonus) Sort a list of (name, score) tuples by score using sorted() with
   key=lambda pair: pair[1].
"""

"""
SUMMARY - WHAT I LEARNED
- Tuples are ordered and immutable; they use round brackets.
- Unpacking assigns tuple items to variables.
- One-item tuples need a trailing comma.
- Functions use tuples to return several values.
- Next lesson: sets.
"""
