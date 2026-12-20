"""
Lesson 04: Operators
====================

INTRODUCTION
Operators are symbols that perform actions on values: adding numbers,
comparing them, or combining conditions. Every calculation and filter in
Data Science (for example "rows where age > 30") is built from operators.

KEY CONCEPTS
- Arithmetic : +  -  *  /  //  %  **
- Comparison : ==  !=  >  <  >=  <=      (result is True or False)
- Logical    : and  or  not
- Assignment : =  +=  -=  *=  /=
- Membership : in  not in
- Identity   : is  is not
- Precedence : ** first, then * / // %, then + -, then comparisons, then not/and/or

SYNTAX
    result = left_value operator right_value
"""

# ---------------------------------------------------------------------------
# Example 1: Arithmetic operators
# ---------------------------------------------------------------------------
a, b = 17, 5
print("Example 1")
print(a + b)     # addition
print(a - b)     # subtraction
print(a * b)     # multiplication
print(a / b)     # true division (always a float)
print(a // b)    # floor division (drops the decimal part)
print(a % b)     # modulus (remainder)
print(a ** 2)    # exponent (power)
# Expected output:
# 22
# 12
# 85
# 3.4
# 3
# 2
# 289

# ---------------------------------------------------------------------------
# Example 2: Comparison operators
# ---------------------------------------------------------------------------
age = 30
print("\nExample 2")
print(age == 30, age != 30, age > 18, age <= 25)
# Expected output:
# True False True False

# ---------------------------------------------------------------------------
# Example 3: Logical operators
# ---------------------------------------------------------------------------
has_degree = True
years_experience = 1
print("\nExample 3")
print(has_degree and years_experience >= 2)   # both must be True
print(has_degree or years_experience >= 2)    # at least one True
print(not has_degree)                         # flips the value
# Expected output:
# False
# True
# False

# ---------------------------------------------------------------------------
# Example 4: Assignment shortcuts
# ---------------------------------------------------------------------------
total = 10
total += 5      # same as total = total + 5
total *= 2      # same as total = total * 2
total -= 3
print("\nExample 4")
print(total)
# Expected output:
# 27

# ---------------------------------------------------------------------------
# Example 5: Membership operators
# ---------------------------------------------------------------------------
languages = ["Python", "R", "SQL"]
print("\nExample 5")
print("Python" in languages)
print("Java" not in languages)
print("th" in "Python")           # works on text too
# Expected output:
# True
# True
# True

# ---------------------------------------------------------------------------
# Example 6: Identity vs equality
# ---------------------------------------------------------------------------
list_a = [1, 2]
list_b = [1, 2]
list_c = list_a
print("\nExample 6")
print(list_a == list_b)    # same contents?
print(list_a is list_b)    # same object in memory?
print(list_a is list_c)    # c points to the same object as a
# Expected output:
# True
# False
# True

# ---------------------------------------------------------------------------
# Example 7: Operator precedence
# ---------------------------------------------------------------------------
print("\nExample 7")
print(2 + 3 * 4)       # multiplication first -> 14
print((2 + 3) * 4)     # brackets first -> 20
print(2 ** 3 ** 2)     # ** goes right to left -> 2 ** 9 = 512
# Expected output:
# 14
# 20
# 512

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Even/odd and remainders
# ---------------------------------------------------------------------------
row_number = 7
print("\nExample 8")
print("Even row" if row_number % 2 == 0 else "Odd row")   # % is great for this
# Expected output:
# Odd row

# ---------------------------------------------------------------------------
# Example 9 (Real-world): Percentage change and filtering rule
# ---------------------------------------------------------------------------
old_sales, new_sales = 12000, 15000
change_percent = (new_sales - old_sales) / old_sales * 100
is_good_month = change_percent > 10 and new_sales > 10000
print("\nExample 9")
print(f"Change: {change_percent:.1f}%")
print("Good month:", is_good_month)
# Expected output:
# Change: 25.0%
# Good month: True

# ---------------------------------------------------------------------------
# Example 10: Chained comparisons
# ---------------------------------------------------------------------------
temperature = 22
print("\nExample 10")
print(15 <= temperature <= 25)     # reads like maths
# Expected output:
# True

"""
PRACTICE EXERCISES
1. Calculate 47 // 5 and 47 % 5, then explain what each means.
2. Compute the average of 80, 90 and 100 using + and /.
3. Check whether a number is divisible by both 3 and 5 using %.
4. Predict: not (True and False) or False. Then run it.
5. Given price_old = 250 and price_new = 200, calculate the percentage
   discount.
6. (Bonus) Use chained comparison to check whether a score is a "B"
   (between 80 and 89 inclusive).
"""

"""
SUMMARY - WHAT I LEARNED
- Arithmetic operators calculate; / always gives a float, // floors.
- Comparison operators give True/False; logical operators combine them.
- += and similar operators shorten updates.
- in checks membership; is checks identity; == checks equal values.
- Use brackets when precedence is unclear.
- Next lesson: working with strings.
"""
