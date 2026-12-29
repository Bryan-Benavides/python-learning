# Numerical Comparisons

Testing numerical values is easy. For example, the following code checks whether a person is 18 years old:

```python
age = 18
print(age == 18)
```

Output:

```
True
```

We can also test whether two numbers are not equal. For example, the following code prints a message if the answer given is incorrect:

```python
answer = 17
if answer != 42:
    print("That is not the correct answer. Please try again!")
```

The conditional test passes because the value of `answer` (17) is not equal to 42. When the test passes, the indented block runs:

```
That is not the correct answer. Please try again!
```

We can also include several mathematical comparisons in our conditional statements:

| Operator | Meaning | Example with `age = 19` | Result |
|----------|---------|--------------------------|--------|
| `<` | Less than | `age < 21` | `True` |
| `<=` | Less than or equal to | `age <= 21` | `True` |
| `>` | Greater than | `age > 21` | `False` |
| `>=` | Greater than or equal to | `age >= 21` | `False` |

Each mathematical comparison can be used as part of an `if` statement, which can help us detect the exact conditions we care about.
