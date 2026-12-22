# Underscores in Numbers

When writing long numbers, you can group the digits using underscores to make the numbers more readable:

```python
universe_age = 14_000_000_000
```

When you print a number defined with underscores, Python prints only the digits:

```python
print(universe_age)
```

Output:
```
14000000000
```

Python ignores the underscores when storing this kind of value. Even if you do not group digits in threes, the value is not affected. To Python, `1000` is the same as `1_000`, which is in turn equal to `10_00`. This feature works for both integers and decimals.
