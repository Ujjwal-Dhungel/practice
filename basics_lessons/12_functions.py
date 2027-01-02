"""
Lesson 12: Functions
====================

INTRODUCTION
A function is a named, reusable block of code. You define it once and call
it whenever needed. Functions keep code organised, avoid repetition and make
programs easier to test. In Data Science you write functions to clean data,
compute metrics and build repeatable pipelines.

KEY CONCEPTS
- def keyword defines a function.
- Parameters are names in the definition; arguments are the values you pass.
- return sends a result back (no return means None).
- Default values: def greet(name="friend").
- Keyword arguments: greet(name="Asha").
- *args collects extra positional arguments; **kwargs extra keyword ones.
- Docstrings describe what a function does.
- Scope: variables created inside a function are local to it.

SYNTAX
    def function_name(parameters):
        # a docstring goes here
        return result
"""

# ---------------------------------------------------------------------------
# Example 1: A simple function
# ---------------------------------------------------------------------------


def greet(name):
    """Print a greeting for the given name."""
    print(f"Hello, {name}!")


print("Example 1")
greet("Asha")
# Expected output:
# Hello, Asha!

# ---------------------------------------------------------------------------
# Example 2: Returning a value
# ---------------------------------------------------------------------------


def add(first, second):
    """Return the sum of two numbers."""
    return first + second


print("\nExample 2")
result = add(3, 4)
print(result)
# Expected output:
# 7

# ---------------------------------------------------------------------------
# Example 3: Default and keyword arguments
# ---------------------------------------------------------------------------


def power(base, exponent=2):
    """Return base raised to exponent (default is the square)."""
    return base ** exponent


print("\nExample 3")
print(power(5))                       # uses default exponent 2
print(power(2, 5))
print(power(exponent=3, base=2))      # keyword arguments, any order
# Expected output:
# 25
# 32
# 8

# ---------------------------------------------------------------------------
# Example 4: Returning multiple values
# ---------------------------------------------------------------------------


def summarize(numbers):
    """Return the minimum, maximum and mean of a list."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


print("\nExample 4")
low, high, mean = summarize([4, 8, 6, 2])
print(low, high, mean)
# Expected output:
# 2 8 5.0

# ---------------------------------------------------------------------------
# Example 5: *args and **kwargs
# ---------------------------------------------------------------------------


def total(*numbers):
    """Add any number of arguments."""
    return sum(numbers)


def show_profile(**details):
    """Print every keyword argument."""
    for key, value in details.items():
        print(f"{key} = {value}")


print("\nExample 5")
print(total(1, 2, 3, 4))
show_profile(name="Asha", age=21)
# Expected output:
# 10
# name = Asha
# age = 21

# ---------------------------------------------------------------------------
# Example 6: Local vs global scope
# ---------------------------------------------------------------------------
message = "global"


def show_scope():
    message = "local"          # a NEW local variable; global is untouched
    return message


print("\nExample 6")
print(show_scope(), message)
# Expected output:
# local global

# ---------------------------------------------------------------------------
# Example 7: Validating input with error handling
# ---------------------------------------------------------------------------


def safe_divide(numerator, denominator):
    """Divide two numbers; return None if the denominator is zero."""
    if denominator == 0:
        return None
    return numerator / denominator


print("\nExample 7")
print(safe_divide(10, 2), safe_divide(5, 0))
# Expected output:
# 5.0 None

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Mean and standard deviation
# ---------------------------------------------------------------------------


def mean(values):
    """Return the average of a list of numbers."""
    return sum(values) / len(values)


def standard_deviation(values):
    """Return the population standard deviation."""
    average = mean(values)
    squared_gaps = [(value - average) ** 2 for value in values]
    return (sum(squared_gaps) / len(values)) ** 0.5


print("\nExample 8")
data = [2, 4, 4, 4, 5, 5, 7, 9]
print(mean(data), standard_deviation(data))
# Expected output:
# 5.0 2.0

# ---------------------------------------------------------------------------
# Example 9 (Real-world): A reusable cleaning function
# ---------------------------------------------------------------------------


def clean_name(raw_name):
    """Strip spaces and capitalise each word."""
    return raw_name.strip().title()


print("\nExample 9")
print([clean_name(n) for n in ["  asha ", "RAVI", "mEEna  "]])
# Expected output:
# ['Asha', 'Ravi', 'Meena']

# ---------------------------------------------------------------------------
# Example 10: Recursion (a function that calls itself)
# ---------------------------------------------------------------------------


def factorial(n):
    """Return n! (n factorial)."""
    if n <= 1:                 # base case stops the recursion
        return 1
    return n * factorial(n - 1)


print("\nExample 10")
print(factorial(5))
# Expected output:
# 120

"""
PRACTICE EXERCISES
1. Write a function that returns the square of a number.
2. Write is_even(number) that returns True or False.
3. Write a function with a default argument that greets "friend" by default.
4. Write a function returning the median of a list of numbers.
5. Write a function using *args that returns the largest of its arguments.
6. Write celsius_to_fahrenheit(c) and test it with 0, 37 and 100.
7. (Bonus) Write a function that returns the n-th Fibonacci number.
"""

"""
SUMMARY - WHAT I LEARNED
- def creates functions; return sends back a result.
- Defaults, keyword arguments, *args and **kwargs make functions flexible.
- Variables inside a function are local.
- Small, well-named functions make data pipelines readable and testable.
- Next lesson: lambda functions.
"""
