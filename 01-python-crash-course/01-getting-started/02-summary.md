# Chapter 1 Summary — Getting Started

## Setup

- Check Python: `python --version` (`python3 --version` on macOS/Linux).
- Install from [python.org](https://python.org/). On Windows, enable **Add Python.exe to PATH**; avoid the Microsoft Store version.
- On macOS, run `Install Certificates.command` if provided.
- Use **VS Code** with the official Python extension for syntax highlighting and easy execution.

## First program

```python
print("Hello Python world!")
```

Output:

```
Hello Python world!
```

`print()` displays text; strings are written between quotes; the `.py` extension identifies a Python file. The interpreter reads and runs the file line by line.

## Ways to run code

| Method | How |
|--------|-----|
| VS Code | **Run > Run Without Debugging** or `Ctrl+F5` |
| Terminal | `python file.py` (or `python3 file.py`) |
| REPL | Run `python`, type after `>>>`, exit with `exit()` or `Ctrl+D` |

The terminal must be in the folder that contains the file.

## Common mistakes

- Misspelling `print` or using `Print` (Python is case-sensitive).
- Forgetting a quote or parenthesis.
- Running the file from the wrong folder.
- Using `python` when only `python3` exists.

Read tracebacks **from bottom to top**: they show the error type, line, and file.

## Key takeaways

- Save programs in `.py` files; use the REPL for quick tests.
- `print()` shows text on screen.
- Check spelling, punctuation, and the working folder when an error appears.
