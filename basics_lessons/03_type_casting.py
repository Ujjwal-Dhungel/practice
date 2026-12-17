"""
Lesson 03: Type Casting
=======================

INTRODUCTION
Type casting (or conversion) means changing a value from one type to another,
for example the text "25" into the number 25. It is essential in Data Science
because data often arrives as text (CSV files, user input, web pages) and must
be converted before you can calculate with it.

KEY CONCEPTS
- int(), float(), str(), bool(), list(), tuple(), set() convert values.
- Implicit casting: Python converts automatically (int + float -> float).
- Explicit casting: YOU call a function to convert.
- Conversions can fail: int("abc") raises a ValueError.

SYNTAX
    int(value)    float(value)    str(value)    bool(value)
"""

# ---------------------------------------------------------------------------
# Example 1: Text to number
# ---------------------------------------------------------------------------
age_text = "25"
age_number = int(age_text)          # convert string to int
print("Example 1")
print(age_number + 5)
# Expected output:
# 30

# ---------------------------------------------------------------------------
# Example 2: Number to text
# ---------------------------------------------------------------------------
score = 95
message = "Your score is " + str(score)   # must convert to join with text
print("\nExample 2")
print(message)
# Expected output:
# Your score is 95

# ---------------------------------------------------------------------------
# Example 3: int vs float conversions
# ---------------------------------------------------------------------------
print("\nExample 3")
print(int(9.99))        # int() cuts off decimals (does NOT round)
print(float(7))         # 7.0
print(int("42"))        # 42
print(round(9.99))      # 10 (rounds)
# Expected output:
# 9
# 7.0
# 42
# 10

# ---------------------------------------------------------------------------
# Example 4: Implicit casting
# ---------------------------------------------------------------------------
result = 5 + 2.5        # int + float -> Python promotes to float
print("\nExample 4")
print(result, type(result).__name__)
# Expected output:
# 7.5 float

# ---------------------------------------------------------------------------
# Example 5: Boolean conversion (truthy and falsy)
# ---------------------------------------------------------------------------
print("\nExample 5")
print(bool(0), bool(""), bool([]), bool(None))      # all falsy
print(bool(1), bool("hi"), bool([0]), bool(-3))     # all truthy
# Expected output:
# False False False False
# True True True True

# ---------------------------------------------------------------------------
# Example 6: Converting collections
# ---------------------------------------------------------------------------
letters = list("data")                # ['d', 'a', 't', 'a']
unique_letters = set(letters)         # removes duplicates
as_tuple = tuple([1, 2, 3])
print("\nExample 6")
print(letters)
print(sorted(unique_letters))         # sorted() makes the order predictable
print(as_tuple)
# Expected output:
# ['d', 'a', 't', 'a']
# ['a', 'd', 't']
# (1, 2, 3)

# ---------------------------------------------------------------------------
# Example 7: Safe conversion with error handling
# ---------------------------------------------------------------------------


def to_int_safe(value, default=0):
    """Convert value to int; return default if conversion fails."""
    try:
        return int(value)
    except (ValueError, TypeError):   # bad text, or None
        return default


print("\nExample 7")
print(to_int_safe("12"), to_int_safe("abc"), to_int_safe(None, -1))
# Expected output:
# 12 0 -1

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Cleaning raw CSV-style data
# ---------------------------------------------------------------------------
raw_prices = ["10.5", "20", "abc", "15.25", ""]    # everything arrives as text
clean_prices = []
for raw in raw_prices:
    try:
        clean_prices.append(float(raw))
    except ValueError:
        print(f"Skipping bad value: {raw!r}")      # !r shows quotes

print("\nExample 8")
print(clean_prices)
print("Total:", sum(clean_prices))
# Expected output (the "Skipping" lines print first, before "Example 8"):
# Skipping bad value: 'abc'
# Skipping bad value: ''
#
# Example 8
# [10.5, 20.0, 15.25]
# Total: 45.75

# ---------------------------------------------------------------------------
# Example 9: Strings with decimals need float() first
# ---------------------------------------------------------------------------
print("\nExample 9")
print(int(float("3.7")))      # int("3.7") would fail
# Expected output:
# 3

"""
PRACTICE EXERCISES
1. Convert the string "100" to an integer and double it.
2. Convert 3.99 to an int. Then use round() instead. Compare the results.
3. Predict the result of bool("False"), bool(0.0) and bool(" ").
4. Given ["1", "2", "x", "4"], build a list of ints, skipping bad values.
5. Convert a list [1, 2, 2, 3, 3, 3] to a set, then back to a sorted list.
6. (Bonus) Write a function that converts "yes"/"no" to True/False.
"""

"""
SUMMARY - WHAT I LEARNED
- int(), float(), str(), bool() convert values between types.
- int() truncates decimals; round() rounds.
- Empty values (0, "", [], None) are falsy; most others are truthy.
- Real data arrives as text, so convert carefully with try/except.
- Next lesson: operators.
"""
