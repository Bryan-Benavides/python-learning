# Using the `range()` Function

Python's `range()` function makes it easy to generate a series of numbers. For example, we can use it to print a series of numbers like this:

```python
for value in range(1, 5):
    print(value)
```

Although this code looks like it should print the numbers 1 through 5, it does not print 5:

```
1
2
3
4
```

In this example, `range()` prints only the numbers 1 through 4. This is another result of the off-by-one behavior you often encounter in programming languages. The `range()` function makes Python start counting at the first value you give it and stop when it reaches the second value you provide. Because it stops at the second value, the output never contains that final value, which in this case would have been 5.

To print the numbers 1 through 5, you would use `range(1, 6)`:

```python
for value in range(1, 6):
    print(value)
```

This time the output starts at 1 and ends at 5:

```
1
2
3
4
5
```

If your output is different from what you expected when using `range()`, try adjusting the final value by 1.

You can also pass a single argument to `range()` so that the sequence of numbers starts at 0. For example, `range(6)` would return the numbers 0 through 5.
