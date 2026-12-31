"""
Lesson 10: if / elif / else
===========================

INTRODUCTION
Programs need to make decisions. Conditional statements run different code
depending on whether a condition is True. In Data Science you use them to
flag outliers, categorise values (low/medium/high) and validate data.

KEY CONCEPTS
- if      : runs a block when the condition is True.
- elif    : "else if", checks another condition.
- else    : runs when nothing above matched.
- Indentation (4 spaces) defines the block. It is required.
- Conditions use comparison and logical operators.
- Ternary expression: value_if_true if condition else value_if_false.

SYNTAX
    if condition:
        ...
    elif other_condition:
        ...
    else:
        ...
"""

# ---------------------------------------------------------------------------
# Example 1: Simple if / else
# ---------------------------------------------------------------------------
age = 20
print("Example 1")
if age >= 18:
    print("Adult")
else:
    print("Minor")
# Expected output:
# Adult

# ---------------------------------------------------------------------------
# Example 2: if / elif / else ladder
# ---------------------------------------------------------------------------
marks = 82
print("\nExample 2")
if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
else:
    grade = "F"
print("Grade:", grade)
# Expected output:
# Grade: B

# ---------------------------------------------------------------------------
# Example 3: Combining conditions
# ---------------------------------------------------------------------------
temperature, is_raining = 28, False
print("\nExample 3")
if temperature > 25 and not is_raining:
    print("Great day for a walk")
else:
    print("Stay inside")
# Expected output:
# Great day for a walk

# ---------------------------------------------------------------------------
# Example 4: Nested if
# ---------------------------------------------------------------------------
has_account, balance = True, 500
print("\nExample 4")
if has_account:
    if balance >= 1000:
        print("Premium customer")
    else:
        print("Standard customer")
# Expected output:
# Standard customer

# ---------------------------------------------------------------------------
# Example 5: Ternary (one-line) expression
# ---------------------------------------------------------------------------
number = 7
label = "even" if number % 2 == 0 else "odd"
print("\nExample 5")
print(number, "is", label)
# Expected output:
# 7 is odd

# ---------------------------------------------------------------------------
# Example 6: Truthy / falsy shortcuts
# ---------------------------------------------------------------------------
items = []
print("\nExample 6")
if not items:                    # empty list is falsy
    print("No items found")
# Expected output:
# No items found

# ---------------------------------------------------------------------------
# Example 7 (Real-world): Categorising values
# ---------------------------------------------------------------------------


def bmi_category(bmi):
    """Return a health category for a BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    return "Obese"


print("\nExample 7")
for bmi_value in (17, 22.5, 27, 33):
    print(bmi_value, "->", bmi_category(bmi_value))
# Expected output:
# 17 -> Underweight
# 22.5 -> Normal
# 27 -> Overweight
# 33 -> Obese

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Data validation before use
# ---------------------------------------------------------------------------
record = {"name": "Asha", "age": -5}
print("\nExample 8")
if record["age"] is None:
    print("Age missing")
elif record["age"] < 0 or record["age"] > 120:
    print("Age looks invalid:", record["age"])
else:
    print("Age OK")
# Expected output:
# Age looks invalid: -5

# ---------------------------------------------------------------------------
# Example 9: Checking membership in a condition
# ---------------------------------------------------------------------------
file_name = "report.csv"
print("\nExample 9")
if file_name.endswith((".csv", ".xlsx")):
    print("Tabular file")
# Expected output:
# Tabular file

# ---------------------------------------------------------------------------
# Example 10: match statement (Python 3.10+) as an alternative ladder
# ---------------------------------------------------------------------------
command = "stop"
print("\nExample 10")
match command:
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown command")     # _ is the catch-all
# Expected output:
# Stopping

"""
PRACTICE EXERCISES
1. Write a program that prints "Positive", "Negative" or "Zero" for a number.
2. Check whether a year is a leap year (divisible by 4, but century years
   must be divisible by 400).
3. Convert a score to a letter grade using if / elif / else.
4. Ask whether a password has at least 8 characters and contains a digit.
5. Use a ternary expression to print "Pass" if marks >= 40 else "Fail".
6. Categorise ages: child (<13), teen (13-19), adult (20-64), senior (65+).
7. (Bonus) Flag a value as an outlier if it is more than 2 times the mean.
"""

"""
SUMMARY - WHAT I LEARNED
- if / elif / else choose which code runs; indentation marks the blocks.
- Combine conditions with and, or, not.
- Empty values are falsy, which gives short readable checks.
- Ternary expressions give compact two-way choices.
- Next lesson: loops.
"""
