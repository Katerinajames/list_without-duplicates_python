# Python List Examples

A Python project with examples using lists.

---

# unique_numbers.py

A Python program that creates a list of 10 numbers without duplicates.

### How It Works

The program asks for a number and adds it to the list only if it is not already in it, using `if new not in numbers`. Duplicates are ignored and do not count, so the program keeps asking until it collects 10 unique numbers. At the end, it prints each number with its index.

### Features

- Empty list with `numbers = []`
- Loop with `while i < n`
- Checking membership with `not in`
- Adding items with `append()`
- Printing index and value with `range(len(numbers))`

### How to Run

```bash
python unique_numbers.py
```

### Example

```
Enter a number
5
Enter a number
5
Enter a number
3
Enter a number
8
...

Our list without duplicates
0 5
1 3
2 8
...

```

## Project Structure

```
.
├── unique_numbers.py
└── README.md
```
