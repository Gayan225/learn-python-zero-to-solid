# Learn Python: Zero → Solid (One Script)

A beginner-friendly Python learning resource implemented as a single, well-commented script.
This repository takes a learner from zero Python knowledge to a solid foundation, including
core programming concepts and the basics of data science with NumPy and Pandas.

This project is suitable for:
- Absolute beginners
- Students learning Python for data science
- Self-learners who want a structured reference
- Educators looking for a compact teaching resource

---------------------------------------------------------------------

WHAT YOU WILL LEARN

CORE PYTHON
- print() and basic arithmetic
- Variables and data types
- Type conversion (int, float, str)
- Optional user input with input()
- Conditional logic (if / elif / else)
- Loops (for, while, break, continue)
- Lists (indexing, slicing, append/remove, sum, len)
- Dictionaries (access, get, update, looping)
- Functions (parameters, return values)
- File handling (read/write using with open)
- Using built-in modules (example: math)

DATA SCIENCE FOUNDATIONS
- NumPy
  - Arrays vs Python lists
  - Vectorized operations
  - Basic statistics (mean, min, max, sum)
  - Boolean masking
  - 2D arrays (rows, columns, axis operations)
- Pandas
  - DataFrames
  - Column operations
  - Row filtering
  - apply() with custom functions
  - Summary statistics (describe)
  - Exporting results to CSV

---------------------------------------------------------------------

REPOSITORY STRUCTURE
```text
learn-python-zero-to-solid/
  ├── learn_python_zero_to_solid.py
  ├── README.md
  ├── EXERCISES.md
  ├── EXERCISES_SOLUTIONS.py
  ├── requirements.txt
  └── .gitignore
```
---------------------------------------------------------------------

REQUIREMENTS

- Python 3.9 or newer
- Required packages:
  - numpy
  - pandas

---------------------------------------------------------------------

SETUP INSTRUCTIONS

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/learn-python-zero-to-solid.git
cd learn-python-zero-to-solid

2. (Recommended) Create a virtual environment

python -m venv .venv

Activate it:

Windows:
.venv\Scripts\activate

macOS / Linux:
source .venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

---------------------------------------------------------------------

HOW TO RUN THE SCRIPT

python learn_python_zero_to_solid.py

The script runs from top to bottom and prints outputs for every concept it demonstrates.

INTERACTIVE INPUT
Interactive input (input()) is disabled by default so the script does not pause execution.
To enable it, open learn_python_zero_to_solid.py and set:

interactive = True

inside the main() function.

---------------------------------------------------------------------

FILES CREATED WHEN YOU RUN THE SCRIPT

example.txt
Created during the file I/O section.
Example contents:

Hello from Python
This is line 2

results.csv
Created during the Pandas section.
Example contents:

Name,Math,Physics,Average,Grade
Alice,90,85,87.5,B
Bob,78,82,80.0,B
Gayan,95,88,91.5,A

You can open results.csv using Excel, Google Sheets, or any spreadsheet software.

---------------------------------------------------------------------

LEARNING PHILOSOPHY

This project:
- Builds concepts gradually
- Shows outputs explicitly
- Avoids hidden shortcuts
- Uses real-world programming patterns
- Emphasizes clarity over brevity

The code is intentionally educational and verbose.

---------------------------------------------------------------------

ROADMAP (README WILL EVOLVE)

Planned future additions:
- Exercises and practice problems
- Data cleaning examples
- Visualization with matplotlib
- Introductory machine learning examples
- Multi-file project structure

---------------------------------------------------------------------

LICENSE

This repository is intended for educational use.
You are free to fork, modify, and share it.

---------------------------------------------------------------------

AUTHOR

Created as a learning resource to help others go from
zero to solid Python foundations, with a focus on clarity,
correctness, and real-world applicability.
