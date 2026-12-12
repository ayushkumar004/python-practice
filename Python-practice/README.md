# Python Practice

A structured Python 3 practice repository covering fundamentals, built-in data structures, functions, and interview-style string/array problems (basic to medium difficulty).

## Repository Structure

```text
Python-practice/
├── README.md
├── .gitignore
├── 01-Basics/
│   ├── variables.py
│   ├── data_types.py
│   ├── conditionals.py
│   ├── loops.py
│   └── type_conversion.py
├── 02-Data-Structures/
│   ├── lists.py
│   ├── tuples.py
│   ├── sets.py
│   └── dictionaries.py
├── 03-Functions/
│   ├── functions.py
│   ├── lambda_functions.py
│   └── recursion.py
└── 04-Strings-And-Arrays/
    ├── string_operations.py
    └── list_operations.py
```

## Prerequisites

- **Python 3.10+** (uses standard built-in libraries only)

Verify Python version:

```bash
python --version
```

## How to Run

Every script is self-contained and can be executed directly:

```bash
python 01-Basics/variables.py
python 04-Strings-And-Arrays/list_operations.py
```

## Sample Outputs

### `01-Basics/conditionals.py`
```text
Ananya   -> Shortlisted for Direct Technical Interview
Rohan    -> Shortlisted for Online Assessment
Karan    -> Not Eligible (Active backlogs)
Sneha    -> Needs More Practice
Marks: 74 -> Result: Pass
```

### `02-Data-Structures/dictionaries.py`
```text
Student Name : Isha
Target Role  : Software Engineer (default)
Updated Dict : {'name': 'Isha', 'branch': 'Computer Science', 'cgpa': 8.92, 'skills': ['Python', 'SQL', 'Git'], 'role': 'Backend Intern'}
Manual frequency count: {'python': 3, 'java': 2, 'sql': 1}
Counter top 2         : [('python', 3), ('java', 2)]
```

### `03-Functions/recursion.py`
```text
Factorial(6)       : 720
Fibonacci(0..7)    : [0, 1, 1, 2, 3, 5, 8, 13]
2^10 (fast_power)  : 1024
GCD(48, 18)        : 6
```

### `04-Strings-And-Arrays/list_operations.py`
```text
Two Sum (target=9)       : (0, 1)
Move Zeros to End        : [1, 3, 12, 0, 0]
Rotate [1,2,3,4,5] by 2  : [4, 5, 1, 2, 3]
```

## Topic Progression

| Folder | Concepts Covered | Difficulty |
| :--- | :--- | :--- |
| `01-Basics` | Variables, swapping, primitive & collection types, conditionals, loops, safe type conversion | Basic |
| `02-Data-Structures` | Lists & comprehensions, tuple unpacking, set algebra & duplicate detection, `dict` & `Counter` | Basic → Easy |
| `03-Functions` | Default args, `*args`/`**kwargs`, `lambda` with `sorted`/`map`/`filter`, memoized recursion, fast power, GCD | Easy → Medium |
| `04-Strings-And-Arrays` | Palindromes, anagrams, Two Sum (`O(n)` hash map), move zeros, array rotation | Easy → Medium |
