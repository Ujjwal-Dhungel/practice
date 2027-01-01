"""
Lesson 11: Loops
================

INTRODUCTION
A loop repeats a block of code. Instead of writing the same line 1,000 times
you write it once and let Python repeat it. In Data Science, loops process
every row of a file, every value in a list, or every item in a collection.

KEY CONCEPTS
- for loop  : repeat once for each item in a sequence.
- while loop: repeat as long as a condition is True.
- range(start, stop, step): generates numbers (stop is excluded).
- break     : leave the loop immediately.
- continue  : skip to the next iteration.
- else on a loop: runs if the loop ended without break.
- enumerate() gives index + item; zip() walks two sequences together.

SYNTAX
    for item in sequence:
        ...
    while condition:
        ...
"""

# ---------------------------------------------------------------------------
# Example 1: for loop over a list
# ---------------------------------------------------------------------------
print("Example 1")
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
# Expected output:
# apple
# banana
# cherry

# ---------------------------------------------------------------------------
# Example 2: range()
# ---------------------------------------------------------------------------
print("\nExample 2")
print(list(range(5)))             # 0..4
print(list(range(2, 10, 3)))      # start 2, stop before 10, step 3
print(list(range(5, 0, -1)))      # counting down
# Expected output:
# [0, 1, 2, 3, 4]
# [2, 5, 8]
# [5, 4, 3, 2, 1]

# ---------------------------------------------------------------------------
# Example 3: while loop
# ---------------------------------------------------------------------------
count = 3
print("\nExample 3")
while count > 0:
    print("Countdown:", count)
    count -= 1                   # without this the loop would never end!
print("Liftoff!")
# Expected output:
# Countdown: 3
# Countdown: 2
# Countdown: 1
# Liftoff!

# ---------------------------------------------------------------------------
# Example 4: break and continue
# ---------------------------------------------------------------------------
print("\nExample 4")
for number in range(1, 10):
    if number % 2 == 0:
        continue                 # skip even numbers
    if number > 7:
        break                    # stop the loop entirely
    print(number)
# Expected output:
# 1
# 3
# 5
# 7

# ---------------------------------------------------------------------------
# Example 5: enumerate and zip
# ---------------------------------------------------------------------------
names = ["Asha", "Ravi"]
marks = [85, 92]
print("\nExample 5")
for index, name in enumerate(names):
    print(index, name)
for name, mark in zip(names, marks):    # pair items by position
    print(name, "scored", mark)
# Expected output:
# 0 Asha
# 1 Ravi
# Asha scored 85
# Ravi scored 92

# ---------------------------------------------------------------------------
# Example 6: Accumulator pattern (running total)
# ---------------------------------------------------------------------------
daily_sales = [120, 150, 90, 200]
total = 0
for sale in daily_sales:
    total += sale
print("\nExample 6")
print("Total:", total, "Average:", total / len(daily_sales))
# Expected output:
# Total: 560 Average: 140.0

# ---------------------------------------------------------------------------
# Example 7: Nested loops (multiplication table)
# ---------------------------------------------------------------------------
print("\nExample 7")
for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += f"{row * col:3}"      # width 3 keeps columns aligned
    print(line)
# Expected output:
#   1  2  3
#   2  4  6
#   3  6  9

# ---------------------------------------------------------------------------
# Example 8: Loop with else
# ---------------------------------------------------------------------------
print("\nExample 8")
for candidate in [4, 6, 8]:
    if candidate % 2 != 0:
        print("Found an odd number")
        break
else:                                  # runs only if no break happened
    print("All numbers are even")
# Expected output:
# All numbers are even

# ---------------------------------------------------------------------------
# Example 9 (Real-world): Finding the maximum manually
# ---------------------------------------------------------------------------
temperatures = [31, 35, 29, 38, 33]
highest = temperatures[0]
for temp in temperatures[1:]:
    if temp > highest:
        highest = temp
print("\nExample 9")
print("Highest temperature:", highest)
# Expected output:
# Highest temperature: 38

# ---------------------------------------------------------------------------
# Example 10 (Real-world): Compound growth with while
# ---------------------------------------------------------------------------
balance, years = 1000.0, 0
while balance < 2000:
    balance *= 1.07                  # 7% growth per year
    years += 1
print("\nExample 10")
print(f"Doubled in {years} years, balance {balance:.2f}")
# Expected output:
# Doubled in 11 years, balance 2104.85

"""
PRACTICE EXERCISES
1. Print the numbers 1 to 10 using a for loop.
2. Print the sum of all even numbers from 1 to 100.
3. Use a while loop to print a countdown from 10 to 1.
4. Print the multiplication table of 7.
5. Given a list of numbers, count how many are greater than 50.
6. Loop through a string and count its vowels.
7. (Bonus) Print a right-angled triangle of stars with 5 rows.
"""

"""
SUMMARY - WHAT I LEARNED
- for loops walk through sequences; while loops repeat on a condition.
- range() generates numbers; stop is excluded.
- break exits, continue skips, loop-else runs when no break happened.
- enumerate() and zip() make loops cleaner.
- Accumulator loops compute totals, counts and maximums.
- Next lesson: functions.
"""
