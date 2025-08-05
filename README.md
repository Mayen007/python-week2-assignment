# Python Week 2 Assignment - List Operations

## Overview

This assignment demonstrates fundamental Python list operations including creating, modifying, and manipulating lists. It covers essential methods like `append()`, `insert()`, `extend()`, `pop()`, `sort()`, and `index()`.

## Assignment Requirements

Complete the following list operations in sequence:

1. Create an empty list called `my_list`
2. Append elements: 10, 20, 30, 40
3. Insert 15 at the second position (index 1)
4. Extend with [50, 60, 70]
5. Remove the last element
6. Sort in ascending order
7. Find and print the index of value 30

## Project Structure

```
python-week2/
├── index.py      # Main implementation
└── README.md     # This file
```

## How to Run

```bash
python index.py
```

**Expected Output:**

```
3
[10, 15, 20, 30, 40, 50, 60]
```

## Key Concepts Learned

- **List Creation**: `my_list = []`
- **Adding Elements**: `append()` vs `extend()`
- **Insertion**: `insert(index, value)`
- **Removal**: `pop()` method
- **Sorting**: `sort()` for in-place sorting
- **Search**: `index()` to find element position

## Notes

- Python uses 0-based indexing (second position = index 1)
- `extend()` adds multiple elements, `append()` adds one element
- `sort()` modifies the original list
