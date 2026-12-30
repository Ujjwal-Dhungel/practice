"""
Lesson 09: Dictionaries
=======================

INTRODUCTION
A dictionary stores data as key -> value pairs, like a real dictionary maps a
word to its meaning. Dictionaries model one row of a dataset (column name ->
value), JSON data from web services, and counters. They are everywhere in
Data Science.

KEY CONCEPTS
- Written with curly brackets: {"key": value}.
- Keys must be unique and immutable (strings, numbers, tuples).
- Values can be anything, including lists and other dictionaries.
- Insertion order is preserved (Python 3.7+).
- Methods: get, keys, values, items, update, pop, setdefault.

SYNTAX
    person = {"name": "Asha", "age": 21}
    person["name"]
"""

# ---------------------------------------------------------------------------
# Example 1: Creating and reading
# ---------------------------------------------------------------------------
person = {"name": "Asha", "age": 21, "city": "Delhi"}
print("Example 1")
print(person["name"], person["age"])
# Expected output:
# Asha 21

# ---------------------------------------------------------------------------
# Example 2: Safe lookup with get()
# ---------------------------------------------------------------------------
print("\nExample 2")
print(person.get("city"))
print(person.get("phone", "not available"))    # default if key is missing
# Expected output:
# Delhi
# not available

# ---------------------------------------------------------------------------
# Example 3: Adding, changing and deleting
# ---------------------------------------------------------------------------
person["email"] = "asha@example.com"    # add new key
person["age"] = 22                      # change existing value
del person["city"]                      # delete a key
print("\nExample 3")
print(person)
# Expected output:
# {'name': 'Asha', 'age': 22, 'email': 'asha@example.com'}

# ---------------------------------------------------------------------------
# Example 4: Looping
# ---------------------------------------------------------------------------
prices = {"apple": 40, "banana": 10, "cherry": 90}
print("\nExample 4")
for fruit, price in prices.items():     # key and value together
    print(f"{fruit}: {price}")
print(list(prices.keys()))
print(list(prices.values()))
# Expected output:
# apple: 40
# banana: 10
# cherry: 90
# ['apple', 'banana', 'cherry']
# [40, 10, 90]

# ---------------------------------------------------------------------------
# Example 5: Checking keys
# ---------------------------------------------------------------------------
print("\nExample 5")
print("apple" in prices)        # "in" checks KEYS
print(40 in prices.values())    # check values explicitly
# Expected output:
# True
# True

# ---------------------------------------------------------------------------
# Example 6 (Real-world): Counting occurrences
# ---------------------------------------------------------------------------
votes = ["A", "B", "A", "C", "A", "B"]
counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1    # start at 0, then add 1
print("\nExample 6")
print(counts)
# Expected output:
# {'A': 3, 'B': 2, 'C': 1}

# ---------------------------------------------------------------------------
# Example 7: Nested dictionaries (like JSON)
# ---------------------------------------------------------------------------
students = {
    "S1": {"name": "Asha", "marks": [85, 90]},
    "S2": {"name": "Ravi", "marks": [70, 95]},
}
print("\nExample 7")
for student_id, info in students.items():
    average = sum(info["marks"]) / len(info["marks"])
    print(student_id, info["name"], average)
# Expected output:
# S1 Asha 87.5
# S2 Ravi 82.5

# ---------------------------------------------------------------------------
# Example 8: Merging dictionaries and update()
# ---------------------------------------------------------------------------
defaults = {"color": "blue", "size": "M"}
custom = {"size": "L"}
settings = {**defaults, **custom}       # later values win
defaults.update({"size": "S", "brand": "X"})
print("\nExample 8")
print(settings)
print(defaults)
# Expected output:
# {'color': 'blue', 'size': 'L'}
# {'color': 'blue', 'size': 'S', 'brand': 'X'}

# ---------------------------------------------------------------------------
# Example 9: Sorting a dictionary by value
# ---------------------------------------------------------------------------
scores = {"Asha": 85, "Ravi": 92, "Meena": 78}
ranked = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)
print("\nExample 9")
print(ranked)
# Expected output:
# [('Ravi', 92), ('Asha', 85), ('Meena', 78)]

# ---------------------------------------------------------------------------
# Example 10: Dictionary comprehension and handling missing keys
# ---------------------------------------------------------------------------
squares = {n: n ** 2 for n in range(1, 5)}
print("\nExample 10")
print(squares)
try:
    print(person["phone"])               # missing key
except KeyError as error:
    print("Missing key:", error)
# Expected output:
# {1: 1, 2: 4, 3: 9, 4: 16}
# Missing key: 'phone'

"""
PRACTICE EXERCISES
1. Create a dictionary for a book (title, author, year) and print each pair.
2. Add a "pages" key, then change the year.
3. Use get() to read a key that does not exist, with a default value.
4. Count how many times each letter appears in "banana".
5. Given {"a": 3, "b": 1, "c": 2}, print the key with the largest value.
6. Build a dictionary of squares for numbers 1 to 10.
7. (Bonus) Invert {"a": 1, "b": 2} into {1: "a", 2: "b"}.
"""

"""
SUMMARY - WHAT I LEARNED
- Dictionaries map unique keys to values and keep insertion order.
- Use get() for safe reads; items() to loop over keys and values.
- They model rows of data, JSON and counters.
- Nested dictionaries represent structured records.
- Next lesson: decisions with if / else.
"""
