# Checking Multiple Conditions

Sometimes you need to check two or more conditions at the same time. Python provides the keywords `and` and `or` for this.

## Using `and`

The `and` operator returns `True` only when **both** conditions are true:

```python
age_0 = 22
age_1 = 18
print(age_0 >= 21 and age_1 >= 21)
```

Output:

```
False
```

If we change `age_1` to `22`, both conditions are true and the result is `True`:

```python
age_0 = 22
age_1 = 22
print(age_0 >= 21 and age_1 >= 21)
```

Output:

```
True
```

To improve readability, we can put the individual tests in parentheses, but it is not required: `(age_0 >= 21) and (age_1 >= 21)`.

## Using `or`

The `or` operator returns `True` when **at least one** condition is true:

```python
age_0 = 22
age_1 = 18
print(age_0 >= 21 or age_1 >= 21)
```

Output:

```
True
```

If both conditions are false, `or` returns `False`.

Both operators can be used directly in an `if` statement:

```python
age = 20
if age >= 18 and age < 21:
    print("You are between 18 and 20 years old.")
```

Output:

```
You are between 18 and 20 years old.
```
