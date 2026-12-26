# Forgetting to Indent

You should always indent the line immediately after the `for` statement in a loop. If you do not, Python will remind you:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
print(magician)
```

The `print()` call should be indented, but it is not. When Python expects an indented block and finds none, it points out the line where it identified the problem:

```
  File "magicians.py", line 3
    print(magician)
    ^
IndentationError: expected an indented block after 'for' statement on line 2
```

Usually this type of error is fixed by indenting the line or lines immediately after the `for` statement.
