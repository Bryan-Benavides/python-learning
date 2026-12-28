# Chapter 4 Summary — Working with Lists

## 1. Looping through a list

A `for` loop repeats a block once for each item:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(magician)
```

Output:

```
alice
david
carolina
```

- The indented block is the loop body and runs for every item.
- Unindented lines after the loop run only once.
- Use meaningful names, especially singular/plural pairs: `for cat in cats:`.

## 2. Indentation errors

| Mistake | Result |
|---------|--------|
| No indentation after `for` | `IndentationError` |
| Missing indentation on an extra line | No error, but the line runs only once |
| Extra indentation | `IndentationError` |
| Indented line after the loop | It repeats for every item |
| Missing colon after `for` | `SyntaxError` |

Some mistakes are **logical errors**: the program runs but produces unexpected output. Check indentation when an action repeats too much or too little.

## 3. Numerical lists

- `range(1, 5)` produces `1, 2, 3, 4`; it stops **before** the second argument.
- `range(6)` produces `0` through `5`.
- `list(range(1, 6))` creates `[1, 2, 3, 4, 5]`.
- `range(2, 11, 2)` sets a step and produces even numbers `2`–`10`.
- `min()`, `max()`, and `sum()` return simple statistics.
- A list comprehension builds a list in one line:

```python
squares = [value ** 2 for value in range(1, 11)]
print(squares)
```

Output:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

## 4. Working with part of a list

A slice uses `items[start:stop:step]`; the stop index is excluded:

| Slice | Result |
|-------|--------|
| `players[0:3]` | First three items |
| `players[1:4]` | Items at indexes 1, 2, 3 |
| `players[:4]` | From the start through index 3 |
| `players[2:]` | From index 2 to the end |
| `players[-3:]` | Last three items |
| `players[0:5:2]` | Every other item |

- Use a slice in a `for` loop to process only part of a list.
- `friend_foods = my_foods[:]` creates an independent **copy**.
- `friend_foods = my_foods` makes both names refer to the **same** list.

## 5. Tuples

A tuple is an immutable sequence written with parentheses:

```python
dimensions = (200, 50)
print(dimensions[0])
```

Output:

```
200
```

- Individual elements cannot be changed; `dimensions[0] = 250` raises `TypeError`.
- A one-item tuple needs a comma: `my_t = (3,)`.
- You can loop through a tuple like a list.
- You can reassign a completely new tuple to the same variable.

Use tuples for values that should not change; use lists when the collection needs to change.

## 6. Styling code with PEP 8

- Use **four spaces** per indentation level; avoid mixing tabs and spaces.
- Keep lines under **80 characters** and comments under **72**.
- Use blank lines to separate logical sections without overusing them.
- Configure the editor to insert four spaces per Tab and show an 80-character guide.

## Quick reference

| Concept | Syntax |
|---------|--------|
| Loop through a list | `for item in items:` |
| Loop through part of a list | `for item in items[:3]:` |
| Range | `range(1, 6)` |
| Range with step | `range(2, 11, 2)` |
| List comprehension | `[value ** 2 for value in range(1, 11)]` |
| Slice | `items[start:stop:step]` |
| Copy a list | `new_list = old_list[:]` |
| Tuple | `dimensions = (200, 50)` |
| Single-item tuple | `my_t = (3,)` |
