#!/usr/bin/env python3
"""
Learn Python: Zero -> Solid (Single Script)
===========================================

This script is a "mini course" in one file. It demonstrates:
- print(), variables, types, type conversion
- input() (optional interactive mode)
- if/elif/else
- while/for loops, break/continue
- lists (append/remove/sum/len)
- dictionaries (get/items)
- functions (return vs print)
- files (write/read, with-context)
- modules (math; optional custom module section)
- NumPy (arrays, 2D arrays, masks, stats)
- Pandas (DataFrame, filtering, apply, describe, CSV save)

How to run:
-----------
1) Install deps (optional sections use numpy/pandas):
   pip install numpy pandas

2) Run:
   python learn_python_zero_to_solid.py

Notes:
------
- This script prints a lot. It’s meant for learning.
- Interactive parts are OFF by default to avoid blocking execution.
"""

from __future__ import annotations

import math
from pathlib import Path


# ============================================================
# 0) Utilities (helper printing)
# ============================================================

def banner(title: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ============================================================
# 1) print() + basic arithmetic
# ============================================================

def section_print_and_arithmetic() -> None:
    banner("1) print() + arithmetic")
    print("Hello, Python!")
    print("2 + 3 =", 2 + 3)

    # Strings vs numbers:
    print("String join:", "42" + "1")   # => "421"
    print("Math add:", 42 + 1)          # => 43


# ============================================================
# 2) Variables + types + conversions
# ============================================================

def section_variables_and_types() -> None:
    banner("2) Variables + types + conversions")
    age = 42
    pi = 3.14159
    name = "Gayan"

    print("age =", age, "| type:", type(age))
    print("pi  =", pi, "| type:", type(pi))
    print("name=", name, "| type:", type(name))

    # Conversions
    print("int('10') + 5 =", int("10") + 5)
    print("str(42) + ' years' =", str(42) + " years")


# ============================================================
# 3) input() (optional) + conversions
# ============================================================

def section_input_optional(interactive: bool = False) -> None:
    banner("3) input() (optional)")
    if not interactive:
        print("Interactive mode is OFF (so the script doesn't pause).")
        print("To try input(), set interactive=True in main().")
        return

    user_name = input("What is your name? ")
    user_age = int(input("How old are you? "))
    print("Hello", user_name)
    print("Next year you will be", user_age + 1)


# ============================================================
# 4) if / elif / else
# ============================================================

def section_conditionals() -> None:
    banner("4) Conditionals: if/elif/else")
    score = 82

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"

    print("score =", score, "-> grade =", grade)

    # Comparison operators reminder
    print("82 == 82?", score == 82)
    print("82 != 90?", score != 90)
    print("82 >= 80?", score >= 80)


# ============================================================
# 5) Loops: while, for, break, continue
# ============================================================

def section_loops() -> None:
    banner("5) Loops: while/for/break/continue")

    # while loop
    i = 1
    while i <= 3:
        print("while i =", i)
        i += 1

    # for loop with range
    for j in range(1, 4):
        print("for j =", j)

    # break/continue demo
    print("break/continue demo:")
    for k in range(1, 6):
        if k == 3:
            continue  # skip 3
        if k == 5:
            break     # stop at 5
        print("k =", k)


# ============================================================
# 6) Lists: indexing, slicing, append/remove, sum/len
# ============================================================

def section_lists() -> None:
    banner("6) Lists")

    numbers = [10, 20, 30, 40]
    print("numbers:", numbers)
    print("first:", numbers[0])
    print("third:", numbers[2])
    print("last:", numbers[-1])
    print("slice [1:3]:", numbers[1:3])

    numbers.append(50)
    print("after append 50:", numbers)

    numbers.remove(20)
    print("after remove 20:", numbers)

    avg = sum(numbers) / len(numbers)
    print("sum =", sum(numbers), "| len =", len(numbers), "| avg =", avg)


# ============================================================
# 7) Dictionaries: access, get, modify, loop items
# ============================================================

def section_dictionaries() -> None:
    banner("7) Dictionaries")

    student = {"name": "Gayan", "age": 42, "grade": "A"}
    print("student dict:", student)

    print("name:", student["name"])
    print("age:", student["age"])

    # Safe access:
    print("grade (get):", student.get("grade"))
    print("email (get):", student.get("email"))  # None
    print("email (get default):", student.get("email", "Not provided"))

    # Modify/add keys
    student["age"] = 43
    student["email"] = "gayan@email.com"
    print("updated student:", student)

    # Loop
    print("Loop items:")
    for key, value in student.items():
        print(key, "->", value)


# ============================================================
# 8) Functions: parameters, return, return vs print
# ============================================================

def add(a: float, b: float) -> float:
    return a + b

def grade_from_score(score: float) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    return "C"

def calculate(a: float, b: float, op: str):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "Invalid operation"

def section_functions() -> None:
    banner("8) Functions")

    print("add(3, 5) =", add(3, 5))
    print("grade_from_score(95) =", grade_from_score(95))
    print("grade_from_score(82) =", grade_from_score(82))
    print("grade_from_score(70) =", grade_from_score(70))

    print("calculate(10, 5, '+') =", calculate(10, 5, "+"))
    print("calculate(10, 5, '/') =", calculate(10, 5, "/"))
    print("calculate(10, 5, '%') =", calculate(10, 5, "%"))


# ============================================================
# 9) Files: write/read (with open)
# ============================================================

def section_files() -> None:
    banner("9) Files: write/read")

    out_path = Path("example.txt")

    # Write
    with out_path.open("w", encoding="utf-8") as f:
        f.write("Hello from Python\n")
        f.write("This is line 2\n")

    # Read entire file
    with out_path.open("r", encoding="utf-8") as f:
        content = f.read()

    print("Content of example.txt:")
    print(content)

    # Read line by line
    print("Line-by-line (stripped):")
    with out_path.open("r", encoding="utf-8") as f:
        for line in f:
            print(line.strip())


# ============================================================
# 10) Modules: built-in 'math'
# ============================================================

def section_modules() -> None:
    banner("10) Modules: math")
    print("math.sqrt(16) =", math.sqrt(16))
    print("math.pi =", math.pi)


# ============================================================
# 11) NumPy: arrays, vectorization, 2D arrays, masks
# ============================================================

def section_numpy() -> None:
    banner("11) NumPy")

    try:
        import numpy as np
    except ImportError:
        print("NumPy not installed. Run: pip install numpy")
        return

    a = np.array([1, 2, 3, 4])
    print("a =", a)

    lst = [1, 2, 3]
    arr = np.array([1, 2, 3])
    print("list + list =", lst + lst)
    print("arr + arr  =", arr + arr)

    arr2 = np.array([10, 20, 30])
    print("arr2 + 5 =", arr2 + 5)
    print("arr2 * 2 =", arr2 * 2)

    data = np.array([80, 90, 75, 88])
    print("mean =", np.mean(data))
    print("min  =", np.min(data))
    print("max  =", np.max(data))
    print("sum  =", np.sum(data))

    x = np.array([10, 20, 30, 40, 50])
    print("x[0]   =", x[0])
    print("x[1:4] =", x[1:4])

    scores = np.array([80, 90, 65, 88, 72])
    print("scores > 75 =", scores > 75)
    print("scores[scores > 75] =", scores[scores > 75])

    passed = scores[scores >= 70]
    print("passed scores:", passed)
    print("pass rate:", len(passed) / len(scores))

    # 2D arrays (tables)
    table = np.array([
        [80, 90, 75],
        [88, 92, 79],
        [70, 65, 60],
    ])
    print("2D table:\n", table)
    print("shape =", table.shape)

    print("first row =", table[0])
    print("second column =", table[:, 1])

    print("overall mean =", np.mean(table))
    print("column means =", np.mean(table, axis=0))
    print("row means =", np.mean(table, axis=1))

    print("values < 70 =", table[table < 70])

    averages = np.mean(table, axis=1)
    print("row averages:", averages)
    print("passed flags:", averages >= 70)
    print("num passed:", np.sum(averages >= 70))


# ============================================================
# 12) Pandas: DataFrame, filtering, apply, describe, CSV save
# ============================================================

def section_pandas() -> None:
    banner("12) Pandas")

    try:
        import pandas as pd
    except ImportError:
        print("Pandas not installed. Run: pip install pandas")
        return

    data = {
        "Name": ["Alice", "Bob", "Gayan"],
        "Math": [90, 78, 95],
        "Physics": [85, 82, 88],
    }
    df = pd.DataFrame(data)
    print("DataFrame:\n", df)

    print("shape:", df.shape)
    print("columns:", list(df.columns))

    print("Math column:\n", df["Math"])

    df["Average"] = (df["Math"] + df["Physics"]) / 2
    print("With Average:\n", df)

    print("Filtered (Average >= 85):\n", df[df["Average"] >= 85])

    #print("describe():\n", df.describe(numeric_only=True))
    print("describe() (numeric columns only):")
    print("describe():\n", df.select_dtypes(include="number").describe())


    def letter(avg: float) -> str:
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        else:
            return "C"

    df["Grade"] = df["Average"].apply(letter)
    print("With Grade:\n", df)

    # Save to CSV (so learners see real workflow)
    out_csv = Path("results.csv")
    df.to_csv(out_csv, index=False)
    print(f"Saved CSV -> {out_csv.resolve()}")


# ============================================================
# main()
# ============================================================

def main() -> None:
    # Toggle this to True if you want input() prompts.
    interactive = False

    section_print_and_arithmetic()
    section_variables_and_types()
    section_input_optional(interactive=interactive)
    section_conditionals()
    section_loops()
    section_lists()
    section_dictionaries()
    section_functions()
    section_files()
    section_modules()
    section_numpy()
    section_pandas()

    banner("DONE")
    print("Tip: Open results.csv and example.txt to see generated files.")


if __name__ == "__main__":
    main()
