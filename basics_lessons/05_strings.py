"""
Lesson 05: Strings
==================

INTRODUCTION
A string is a sequence of characters, i.e. text. Names, addresses, product
reviews and column headers are all strings. In Data Science a large share of
cleaning work is string work: trimming spaces, fixing case, splitting and
searching text.

KEY CONCEPTS
- Create strings with single, double or triple quotes.
- Strings are immutable: methods return NEW strings.
- Indexing starts at 0; negative indexes count from the end.
- Slicing: text[start:stop:step] (stop is excluded).
- f-strings: f"Hello {name}" is the modern way to format text.

COMMON METHODS
    upper() lower() title() strip() replace() split() join()
    startswith() endswith() find() count()
"""

# ---------------------------------------------------------------------------
# Example 1: Creating strings and basic operations
# ---------------------------------------------------------------------------
language = "Python"
print("Example 1")
print(len(language))          # number of characters
print(language + " 3")        # concatenation (joining)
print(language * 2)           # repetition
# Expected output:
# 6
# Python 3
# PythonPython

# ---------------------------------------------------------------------------
# Example 2: Indexing and slicing
# ---------------------------------------------------------------------------
word = "DataScience"
print("\nExample 2")
print(word[0])        # first character
print(word[-1])       # last character
print(word[0:4])      # characters 0..3
print(word[4:])       # from index 4 to the end
print(word[::-1])     # reversed
# Expected output:
# D
# e
# Data
# Science
# ecneicSataD

# ---------------------------------------------------------------------------
# Example 3: Changing case and cleaning spaces
# ---------------------------------------------------------------------------
messy = "   hELLo WoRLd   "
print("\nExample 3")
print(messy.strip())              # remove spaces at both ends
print(messy.strip().lower())
print(messy.strip().title())
print(messy.strip().upper())
# Expected output:
# hELLo WoRLd
# hello world
# Hello World
# HELLO WORLD

# ---------------------------------------------------------------------------
# Example 4: Searching and replacing
# ---------------------------------------------------------------------------
sentence = "data science is fun, data is everywhere"
print("\nExample 4")
print(sentence.count("data"))              # how many times
print(sentence.find("science"))            # index of first match (-1 if none)
print(sentence.replace("data", "DATA"))
print(sentence.startswith("data"))
# Expected output:
# 2
# 5
# DATA science is fun, DATA is everywhere
# True

# ---------------------------------------------------------------------------
# Example 5: Splitting and joining
# ---------------------------------------------------------------------------
csv_line = "Asha,21,Delhi"
parts = csv_line.split(",")        # text -> list
print("\nExample 5")
print(parts)
print(" | ".join(parts))           # list -> text
# Expected output:
# ['Asha', '21', 'Delhi']
# Asha | 21 | Delhi

# ---------------------------------------------------------------------------
# Example 6: f-strings and number formatting
# ---------------------------------------------------------------------------
name, accuracy, population = "Model A", 0.91234, 1234567
print("\nExample 6")
print(f"{name} accuracy: {accuracy:.2%}")      # percentage, 2 decimals
print(f"Population: {population:,}")            # thousands separator
print(f"{'left':<8}|{'right':>8}|")             # alignment
# Expected output:
# Model A accuracy: 91.23%
# Population: 1,234,567
# left    |   right|

# ---------------------------------------------------------------------------
# Example 7: Checking string content
# ---------------------------------------------------------------------------
print("\nExample 7")
print("12345".isdigit(), "abc".isalpha(), "abc123".isalnum(), "   ".isspace())
# Expected output:
# True True True True

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Cleaning column names
# ---------------------------------------------------------------------------
raw_columns = [" First Name ", "AGE", "Home City "]
clean_columns = [c.strip().lower().replace(" ", "_") for c in raw_columns]
print("\nExample 8")
print(clean_columns)
# Expected output:
# ['first_name', 'age', 'home_city']

# ---------------------------------------------------------------------------
# Example 9 (Real-world): Simple word frequency
# ---------------------------------------------------------------------------
review = "Great product great price"
frequency = {}
for token in review.lower().split():
    frequency[token] = frequency.get(token, 0) + 1
print("\nExample 9")
print(frequency)
# Expected output:
# {'great': 2, 'product': 1, 'price': 1}

# ---------------------------------------------------------------------------
# Example 10: Multi-line strings and escape characters
# ---------------------------------------------------------------------------
poem = """Line one
Line two"""
print("\nExample 10")
print(poem)
print("Tab:\tafter tab")
print("Quote: \"hi\"")
# Expected output:
# Line one
# Line two
# Tab:	after tab
# Quote: "hi"

"""
PRACTICE EXERCISES
1. Print the first and last character of your name, and its length.
2. Reverse the string "machine learning" using slicing.
3. Clean "  Data   " so it is lowercase with no surrounding spaces.
4. Split "red,green,blue" into a list, then join it with " - ".
5. Count how many vowels are in "data science".
6. Format the float 0.8765 as a percentage with 1 decimal place.
7. (Bonus) Check whether a word is a palindrome (e.g. "level").
"""

"""
SUMMARY - WHAT I LEARNED
- Strings are immutable sequences of characters.
- Indexing and slicing extract parts; negative indexes count backwards.
- Methods like strip(), lower(), replace(), split() and join() clean text.
- f-strings are the cleanest way to build output.
- Next lesson: lists.
"""
