"""
Lesson 08: Sets
===============

INTRODUCTION
A set is an unordered collection of UNIQUE items. If you add the same value
twice, only one copy is kept. Sets are perfect for removing duplicates,
finding unique categories in a column, and comparing groups.

KEY CONCEPTS
- Written with curly brackets: {1, 2, 3}. An empty set is set(), not {}.
- No duplicates, no guaranteed order, no indexing.
- Fast membership tests with "in".
- Set maths: union |, intersection &, difference -, symmetric difference ^.

SYNTAX
    my_set = {"a", "b"}
    my_set.add("c")
"""

# ---------------------------------------------------------------------------
# Example 1: Creating a set removes duplicates
# ---------------------------------------------------------------------------
numbers = {1, 2, 2, 3, 3, 3}
print("Example 1")
print(sorted(numbers), len(numbers))     # sorted() for predictable display
# Expected output:
# [1, 2, 3] 3

# ---------------------------------------------------------------------------
# Example 2: Adding and removing
# ---------------------------------------------------------------------------
tags = {"python", "data"}
tags.add("ml")              # add one item
tags.discard("sql")         # discard: no error if the item is missing
tags.remove("data")         # remove: KeyError if missing
print("\nExample 2")
print(sorted(tags))
# Expected output:
# ['ml', 'python']

# ---------------------------------------------------------------------------
# Example 3: Union, intersection, difference
# ---------------------------------------------------------------------------
team_a = {"Asha", "Ravi", "Meena"}
team_b = {"Ravi", "John"}
print("\nExample 3")
print(sorted(team_a | team_b))     # everyone
print(sorted(team_a & team_b))     # in both
print(sorted(team_a - team_b))     # only in A
print(sorted(team_a ^ team_b))     # in one but not both
# Expected output:
# ['Asha', 'John', 'Meena', 'Ravi']
# ['Ravi']
# ['Asha', 'Meena']
# ['Asha', 'John', 'Meena']

# ---------------------------------------------------------------------------
# Example 4: Subset and superset checks
# ---------------------------------------------------------------------------
small = {1, 2}
large = {1, 2, 3, 4}
print("\nExample 4")
print(small.issubset(large), large.issuperset(small), small.isdisjoint({9}))
# Expected output:
# True True True

# ---------------------------------------------------------------------------
# Example 5 (Real-world): Unique values in a column
# ---------------------------------------------------------------------------
city_column = ["Delhi", "Pune", "Delhi", "Goa", "Pune", "Delhi"]
unique_cities = set(city_column)
print("\nExample 5")
print(len(unique_cities), "unique cities:", sorted(unique_cities))
# Expected output:
# 3 unique cities: ['Delhi', 'Goa', 'Pune']

# ---------------------------------------------------------------------------
# Example 6: Remove duplicates but keep original order
# ---------------------------------------------------------------------------
data = [3, 1, 3, 2, 1]
seen = set()
ordered_unique = []
for value in data:
    if value not in seen:
        seen.add(value)
        ordered_unique.append(value)
print("\nExample 6")
print(ordered_unique)
# Expected output:
# [3, 1, 2]

# ---------------------------------------------------------------------------
# Example 7: Fast membership test
# ---------------------------------------------------------------------------
allowed_ids = {101, 102, 103}
print("\nExample 7")
print(102 in allowed_ids, 999 in allowed_ids)
# Expected output:
# True False

# ---------------------------------------------------------------------------
# Example 8 (Real-world): Finding customers who bought both products
# ---------------------------------------------------------------------------
bought_phone = {"C1", "C2", "C3"}
bought_case = {"C2", "C3", "C4"}
print("\nExample 8")
print("Bought both:", sorted(bought_phone & bought_case))
print("Phone only:", sorted(bought_phone - bought_case))
# Expected output:
# Bought both: ['C2', 'C3']
# Phone only: ['C1']

# ---------------------------------------------------------------------------
# Example 9: Set comprehension and empty sets
# ---------------------------------------------------------------------------
squares = {n ** 2 for n in [1, -1, 2, -2]}   # duplicates vanish
empty = set()                                 # {} would make a dict!
print("\nExample 9")
print(sorted(squares), type(empty).__name__, type({}).__name__)
# Expected output:
# [1, 4] set dict

"""
PRACTICE EXERCISES
1. Convert [1, 1, 2, 3, 3] to a set and print how many unique items it has.
2. Find the common elements of {1, 2, 3, 4} and {3, 4, 5}.
3. Find the items only in the first set of exercise 2.
4. Given a list of email addresses with duplicates, count the unique ones.
5. Add an item to a set, then remove it safely with discard().
6. Check whether {"a", "b"} is a subset of {"a", "b", "c"}.
7. (Bonus) From two lists of words, print words that appear in only one list.
"""

"""
SUMMARY - WHAT I LEARNED
- Sets store unique, unordered items; they are not indexable.
- Use set() for an empty set; {} is an empty dictionary.
- Union, intersection and difference answer "who is in which group?".
- Sets quickly find unique values and test membership.
- Next lesson: dictionaries.
"""
