"""
Lesson 06: Lists
================

INTRODUCTION
A list is an ordered, changeable collection of items written in square
brackets. Lists are the workhorse of Python and the mental model behind
columns of data: a list of ages, a list of names, a list of prices.

KEY CONCEPTS
- Ordered: items keep their position (index starts at 0).
- Mutable: you can add, remove and change items.
- Can hold mixed types, but data work usually keeps one type per list.
- Methods: append, insert, extend, remove, pop, sort, reverse, index, count.

SYNTAX
    my_list = [item1, item2, item3]
    my_list[0]          # first item
    my_list[1:3]        # slice
"""

# ---------------------------------------------------------------------------
# Example 1: Creating and accessing
# ---------------------------------------------------------------------------
scores = [85, 92, 78, 90, 66]
print("Example 1")
print(scores[0], scores[-1], scores[1:3], len(scores))
# Expected output:
# 85 66 [92, 78] 5

# ---------------------------------------------------------------------------
# Example 2: Adding items
# ---------------------------------------------------------------------------
fruits = ["apple", "banana"]
fruits.append("cherry")          # add to the end
fruits.insert(1, "mango")        # add at index 1
fruits.extend(["kiwi", "plum"])  # add several
print("\nExample 2")
print(fruits)
# Expected output:
# ['apple', 'mango', 'banana', 'cherry', 'kiwi', 'plum']

# ---------------------------------------------------------------------------
# Example 3: Removing items
# ---------------------------------------------------------------------------
colors = ["red", "green", "blue", "green"]
colors.remove("green")        # removes the FIRST match
last = colors.pop()           # removes and returns the last item
print("\nExample 3")
print(colors, last)
# Expected output:
# ['red', 'blue'] green

# ---------------------------------------------------------------------------
# Example 4: Changing items
# ---------------------------------------------------------------------------
temps = [20, 22, 25]
temps[1] = 23                 # replace by index
print("\nExample 4")
print(temps)
# Expected output:
# [20, 23, 25]

# ---------------------------------------------------------------------------
# Example 5: Sorting
# ---------------------------------------------------------------------------
numbers = [5, 2, 9, 1]
print("\nExample 5")
print(sorted(numbers))                   # returns a new sorted list
print(sorted(numbers, reverse=True))
numbers.sort()                           # sorts in place
print(numbers)
# Expected output:
# [1, 2, 5, 9]
# [9, 5, 2, 1]
# [1, 2, 5, 9]

# ---------------------------------------------------------------------------
# Example 6: Useful built-in functions
# ---------------------------------------------------------------------------
marks = [70, 80, 90, 100]
print("\nExample 6")
print(sum(marks), min(marks), max(marks))
print("Average:", sum(marks) / len(marks))
# Expected output:
# 340 70 100
# Average: 85.0

# ---------------------------------------------------------------------------
# Example 7: Looping through a list
# ---------------------------------------------------------------------------
print("\nExample 7")
for position, city in enumerate(["Delhi", "Pune", "Goa"], start=1):
    print(position, city)           # enumerate gives index + value
# Expected output:
# 1 Delhi
# 2 Pune
# 3 Goa

# ---------------------------------------------------------------------------
# Example 8: Copying a list (a classic beginner trap)
# ---------------------------------------------------------------------------
original = [1, 2, 3]
alias = original            # NOT a copy: both names point to one list
real_copy = original.copy()  # a true copy
alias.append(4)
print("\nExample 8")
print(original, real_copy)
# Expected output:
# [1, 2, 3, 4] [1, 2, 3]

# ---------------------------------------------------------------------------
# Example 9: Nested lists (rows and columns)
# ---------------------------------------------------------------------------
table = [
    ["Asha", 85],
    ["Ravi", 92],
]
print("\nExample 9")
print(table[1][0], table[1][1])    # row 1, then column
# Expected output:
# Ravi 92

# ---------------------------------------------------------------------------
# Example 10 (Real-world): Basic statistics by hand
# ---------------------------------------------------------------------------
daily_sales = [120, 150, 90, 200, 175]
mean_sales = sum(daily_sales) / len(daily_sales)
sorted_sales = sorted(daily_sales)
median_sales = sorted_sales[len(sorted_sales) // 2]   # odd count: middle value
print("\nExample 10")
print(f"Mean: {mean_sales}, Median: {median_sales}")
# Expected output:
# Mean: 147.0, Median: 150

"""
PRACTICE EXERCISES
1. Create a list of 5 numbers and print the first, last and middle items.
2. Append two items, remove one, then print the list.
3. Sort a list of names alphabetically and in reverse order.
4. Given [3, 8, 1, 9], print the sum, max, min and average.
5. Make a copy of a list, change the copy, and prove the original is unchanged.
6. Use a loop to print every item in a list with its position.
7. (Bonus) Remove duplicates from [1, 2, 2, 3, 3] while keeping the order.
"""

"""
SUMMARY - WHAT I LEARNED
- Lists are ordered and mutable; indexes start at 0.
- append/insert/extend add; remove/pop delete; sort/sorted order.
- sum, min, max and len summarise numeric lists.
- Assignment does not copy a list; use .copy().
- Next lesson: tuples.
"""
