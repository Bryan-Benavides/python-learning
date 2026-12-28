# Chapter 2 Summary — Variables and Simple Data Types

## 1. Variables

A variable is a **label** that refers to a value:

```python
message = "Hello Python world!"
print(message)
```

Output:

```
Hello Python world!
```

### Naming rules

- Only letters, numbers, and underscores; cannot start with a number (`message_1` yes, `1_message` no).
- No spaces: use `greeting_message`.
- Do not use keywords or built-in names such as `print`.
- Use short, descriptive names (`student_name`, not `s_n`).
- Lowercase for normal variables; uppercase for constants (`MAX_CONNECTIONS`).
- A `NameError` means a name is misspelled or was used before assignment.

## 2. Strings

A string is text inside quotes. Methods return a new string; they do not change the original:

| Method | Result for `"Ada Lovelace"` |
|--------|-----------------------------|
| `title()` | `Ada Lovelace` |
| `upper()` | `ADA LOVELACE` |
| `lower()` | `ada lovelace` |
| `strip()` / `lstrip()` / `rstrip()` | Removes whitespace from both ends / left / right |
| `removeprefix("Ada ")` | `Lovelace` |

### f-strings

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")
```

Output:

```
Hello, Ada Lovelace!
```

### Whitespace and quotes

- `\t` inserts a tab; `\n` starts a new line.
- If a string contains an apostrophe, use double quotes:
  `message = "One of Python's strengths is its diverse community."`
  Single quotes cause a `SyntaxError`.

## 3. Numbers

| Operation | Symbol | Example |
|-----------|--------|---------|
| Addition | `+` | `2 + 3` = `5` |
| Subtraction | `-` | `3 - 2` = `1` |
| Multiplication | `*` | `2 * 3` = `6` |
| Division | `/` | `3 / 2` = `1.5` |
| Exponentiation | `**` | `3 ** 2` = `9` |

- Division with `/` always produces a float, even for exact results (`4 / 2` = `2.0`).
- Normal order of operations applies; parentheses change it.
- Floats can show precision effects: `0.1 + 0.2` = `0.30000000000000004` (normal).
- Underscores make numbers readable: `14_000_000_000`.
- Multiple assignment: `x, y, z = 0, 0, 0`.
- Constants use uppercase by convention: `MAX_CONNECTIONS = 5000`.

## 4. Comments and The Zen of Python

- Comments start with `#` and explain **what** the code does and **why**.
- Run `import this` in the REPL to read *The Zen of Python*.
- Main ideas: simple is better than complex, readability counts, and there should be one obvious way to do it.

## Key takeaways

- Variables refer to values; strings, integers, and floats are the basic data types.
- Use f-strings and string methods to format text.
- Read error messages carefully: most early errors are typos, missing quotes, or wrong names.
