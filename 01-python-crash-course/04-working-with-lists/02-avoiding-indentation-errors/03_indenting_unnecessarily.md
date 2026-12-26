# Indenting Unnecessarily

If you accidentally indent a line that should not be indented, Python lets you know about the unexpected indentation:

```python
message = "Hello Python world!"
    print(message)
```

We do not need to indent the `print()` call because it is not part of a loop; that is why Python reports this error:

```
  File "hello_world.py", line 2
    print(message)
    ^
IndentationError: unexpected indent
```

You can avoid this type of error by using indentation only when you have a specific reason to do so. In the programs we are writing for now, the only lines that should be indented are the actions that should repeat with each item in a `for` loop.
