# Checking for Inequality

When you want to determine whether two values are not equal, you can combine an exclamation mark with an equals sign (`!=`). The exclamation mark means "not", as in many programming languages.

Let's use another `if` statement to examine how the inequality operator works. We will store a pizza ingredient in a variable and print a message if the customer does not ask for anchovies:

```python
requested_topping = 'mushrooms'
if requested_topping != 'anchovies':
    print("Hold the anchovies!")
```

This code compares the value of `requested_topping` with the value `'anchovies'`. If these two values do not match, Python returns `True` and runs the code following the `if` statement. If both values match, Python returns `False` and does not run that code.

Because the value of `requested_topping` is not `'anchovies'`, the `print()` function runs:

```
Hold the anchovies!
```

Most conditional expressions you write will check for equality, but sometimes it can be more efficient to look for inequality.
