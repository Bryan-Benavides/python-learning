# Forgetting the Colon

The colon at the end of a `for` statement tells Python to interpret the next line as the start of a loop.

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians
    print(magician)
```

If you accidentally omit the colon, you get a syntax error, because Python will not know exactly what you want to do:

```
  File "magicians.py", line 2
    for magician in magicians
    ^
SyntaxError: expected ':'
```

Python does not know whether we simply forgot the colon or whether we meant to write more code to set up a more complex loop. If the interpreter can identify a possible fix, it will suggest it, such as adding a colon at the end of a line (as it does here with the message `expected ':'`). Some errors have an easy, obvious fix, thanks to Python's suggestions. Other errors are much harder to resolve, even when the fix involves a single character. Do not feel bad when it takes you a long time to find a small error; you are not alone.
