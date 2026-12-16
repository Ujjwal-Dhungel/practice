"""
Lesson 02: Data Types
=====================

INTRODUCTION
Every value in Python has a type, which tells Python what the value is and
what you can do with it. You can add two numbers, but you cannot sensibly
add a number to a word. In Data Science, knowing a column's type (number,
text, date, True/False) decides how you clean and analyse it.

KEY CONCEPTS
- int      : whole numbers          (42, -7)
- float    : decimal numbers        (3.14, -0.5)
- str      : text                   ("hello")
- bool     : True or False
- NoneType : the special value None, meaning "no value"
- list, tuple, set, dict: collections (covered in later lessons)

SYNTAX
    type(value)               # shows the type
    isinstance(value, int)    # True if value is an int
"""

# ---------------------------------------------------------------------------
# Example 1: The basic types
# ---------------------------------------------------------------------------
whole_number = 10
decimal_number = 10.5
text = "Data Science"
flag = False
nothing = None

print("Example 1")
for item in (whole_number, decimal_number, text, flag, nothing):
    print(item, "->", type(item).__name__)   # __name__ gives a short type name
# Expected output:
# 10 -> int
# 10.5 -> float
# Data Science -> str
# False -> bool
# None -> NoneType

# ---------------------------------------------------------------------------
# Example 2: Integers can be arbitrarily large
# ---------------------------------------------------------------------------
big_number = 2 ** 100
print("\nExample 2")
print(big_number)
# Expected output:
# 1267650600228229401496703205376

# ---------------------------------------------------------------------------
# Example 3: Float precision surprise
# ---------------------------------------------------------------------------
print("\nExample 3")
print(0.1 + 0.2)                    # computers store decimals approximately
print(round(0.1 + 0.2, 2))          # round() fixes it for display
# Expected output:
# 0.30000000000000004
# 0.3

# ---------------------------------------------------------------------------
# Example 4: Booleans are really numbers underneath
# ---------------------------------------------------------------------------
print("\nExample 4")
print(True + True)                  # True counts as 1
print(isinstance(True, int))        # bool is a subtype of int
# Expected output:
# 2
# True

# ---------------------------------------------------------------------------
# Example 5: Collections at a glance
# ---------------------------------------------------------------------------
scores = [90, 80, 70]               # list: ordered, changeable
point = (3, 4)                      # tuple: ordered, fixed
unique_tags = {"a", "b"}            # set: unique items, unordered
person = {"name": "Asha"}           # dict: key -> value pairs

print("\nExample 5")
print(type(scores).__name__, type(point).__name__,
      type(unique_tags).__name__, type(person).__name__)
# Expected output:
# list tuple set dict

# ---------------------------------------------------------------------------
# Example 6: Mutable vs immutable
# ---------------------------------------------------------------------------
# Immutable (cannot change in place): int, float, str, bool, tuple
# Mutable (can change in place): list, set, dict
numbers = [1, 2, 3]
numbers.append(4)                   # lists can be modified
print("\nExample 6")
print(numbers)
# Expected output:
# [1, 2, 3, 4]

# ---------------------------------------------------------------------------
# Example 7 (Real-world): A single row from a dataset
# ---------------------------------------------------------------------------
customer = {
    "id": 101,               # int
    "name": "Ravi",          # str
    "balance": 2500.75,      # float
    "is_active": True,       # bool
    "last_order": None,      # no order yet
}
print("\nExample 7")
for column, value in customer.items():
    print(f"{column:<10} {type(value).__name__}")
# Expected output:
# id         int
# name       str
# balance    float
# is_active  bool
# last_order NoneType

# ---------------------------------------------------------------------------
# Example 8: Using isinstance() to validate input
# ---------------------------------------------------------------------------


def describe(value):
    """Return a friendly description of a value's type."""
    if isinstance(value, bool):          # check bool before int!
        return "a boolean"
    if isinstance(value, (int, float)):
        return "a number"
    if isinstance(value, str):
        return "text"
    return "something else"


print("\nExample 8")
print(describe(5), "|", describe("hi"), "|", describe(True), "|", describe([1]))
# Expected output:
# a number | text | a boolean | something else

"""
PRACTICE EXERCISES
1. Create one variable of each basic type and print its type.
2. Predict then check: type(5 / 2), type(5 // 2), type("5"), type(5 > 2).
3. Why does 0.1 + 0.2 not equal 0.3 exactly? Write one sentence, then
   compare them with round().
4. Make a dictionary describing a product (name, price, in_stock) and print
   the type of every value.
5. Write a function that returns True if a value is a number (int or float)
   but not a bool.
6. (Bonus) What is type(None)?
"""

"""
SUMMARY - WHAT I LEARNED
- Core types: int, float, str, bool, NoneType.
- type() shows a type; isinstance() checks it.
- Floats are approximate; use round() for display.
- Mutable types can change in place; immutable ones cannot.
- Next lesson: converting between types.
"""
