# if-else Statements

We often want to perform an action when a conditional test passes and a different action in all other cases. Python's `if-else` syntax makes this possible. An `if-else` block is similar to a simple `if` statement, but the `else` statement lets us define an action or set of actions that run when the conditional test fails.

Let's show the same message as before if the person is old enough to vote, but now add a message for those who cannot vote yet:

```python
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")
```

If the conditional test passes, the first block of `print()` calls runs. If the test evaluates to `False`, the `else` block runs. Because `age` is less than 18 in this case, the conditional test fails and the code in the `else` block runs:

```
Sorry, you are too young to vote.
Please register to vote as soon as you turn 18!
```

This code works because there are only two possible situations to evaluate: either the person is old enough to vote or they are not. The `if-else` structure works in situations where we want Python to always run one of two possible actions. In a simple `if-else` chain like this one, one of the two actions will always run.
