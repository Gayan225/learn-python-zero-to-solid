"""
EXERCISES_SOLUTIONS.py
=====================

Solutions for exercises in EXERCISES.md
Covers: Python basics, control flow, data structures,
functions, files, NumPy, and Pandas.

You can run this file directly:
    python EXERCISES_SOLUTIONS.py
"""

print("=" * 60)
print("SECTION 1 — BASIC PYTHON")
print("=" * 60)

print("Gayan")
print(42)

print(7 + 3)
print(10 * 4)
print(20 / 5)

print("10" + "5")
print(10 + 5)

print("=" * 60)
print("SECTION 2 — VARIABLES & TYPES")
print("=" * 60)

name = "Gayan"
age = 42
height = 5.9

print(name, type(name))
print(age, type(age))
print(height, type(height))

x = int("42")
print(x + 8)

print("=" * 60)
print("SECTION 3 — CONDITIONALS")
print("=" * 60)

n = 5
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

score = 82
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")

print("=" * 60)
print("SECTION 4 — LOOPS")
print("=" * 60)

for i in range(1, 11):
    print(i)

i = 1
while i <= 10:
    print(i)
    i += 1

for i in range(1, 21):
    if i % 2 == 0:
        print(i)

for i in range(1, 21):
    if i == 7:
        break
    print(i)

print("=" * 60)
print("SECTION 5 — LISTS")
print("=" * 60)

nums = [10, 20, 30, 40, 50]
print(nums)
print(nums[0])
print(nums[-1])

nums.append(60)
nums.remove(20)
print(nums)

print(sum(nums) / len(nums))

print("=" * 60)
print("SECTION 6 — DICTIONARIES")
print("=" * 60)

student = {
    "name": "Gayan",
    "age": 42,
    "major": "Mathematics"
}

print(student)
print(student.get("email"))
print(student.get("email", "Not provided"))

for k, v in student.items():
    print(k, "->", v)

print("=" * 60)
print("SECTION 7 — FUNCTIONS")
print("=" * 60)

def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

print(add(3, 5))
print(is_even(10))
print(is_even(7))
print(letter_grade(95))
print(letter_grade(82))
print(letter_grade(70))
print(letter_grade(40))

print("=" * 60)
print("SECTION 8 — FILES")
print("=" * 60)

with open("test.txt", "w", encoding="utf-8") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")

with open("test.txt", "r", encoding="utf-8") as f:
    print(f.read())

with open("test.txt", "a", encoding="utf-8") as f:
    f.write("Line 3\n")

print("=" * 60)
print("SECTION 9 — NUMPY")
print("=" * 60)

import numpy as np

a = np.arange(1, 11)
print(a)
print(a * 3)
print(np.mean(a))
print(np.min(a))
print(np.max(a))
print(a[a > 5])

print("=" * 60)
print("SECTION 10 — PANDAS")
print("=" * 60)

import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Gayan"],
    "Math": [90, 78, 95],
    "Science": [85, 82, 88]
})

df["Average"] = (df["Math"] + df["Science"]) / 2
df["Grade"] = df["Average"].apply(letter_grade)

print(df)

df.to_csv("students_results.csv", index=False)
print("Saved students_results.csv")

print("=" * 60)
print("ALL EXERCISE SOLUTIONS COMPLETED")
print("=" * 60)
