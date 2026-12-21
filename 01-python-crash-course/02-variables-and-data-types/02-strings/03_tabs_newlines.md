# Adding Whitespace with Tabs and Newlines

In programming, "whitespace" is any character that does not print, such as a space, a tab, or a line break. We can use whitespace to organize output so it is more readable.

To add a tab to text, use the `\t` character combination:

```python
print("Python")
print("\tPython")
```

Output:

```
Python
    Python
```

To add a new line in a string, use the `\n` character combination:

```python
print("Languages:\nPython\nC\nJavaScript")
```

Output:

```
Languages:
Python
C
JavaScript
```

You can also combine tabs and newlines in the same string. The string `"\n\t"` tells Python to move to a new line and start it with a tab. The following example shows how to use a single-line string to produce four lines of output:

```python
print("Languages:\n\tPython\n\tC\n\tJavaScript")
```

Output:

```
Languages:
    Python
    C
    JavaScript
```

Newlines and tabs will be very useful in the next chapters, where we will start producing many lines of output from a few lines of code.
