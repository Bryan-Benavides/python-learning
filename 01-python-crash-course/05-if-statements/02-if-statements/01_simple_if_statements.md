# Simple if Statements

The simplest kind of `if` statement has one test and one action:

```python
if conditional_test:
    do something
```

We can put any conditional test in the first line and almost any action in the indented block after the test. If the conditional test evaluates to `True`, Python runs the code after the `if` statement. If the test evaluates to `False`, Python ignores that part of the code.

Suppose we have a variable that represents a person's age and we want to know whether that person is old enough to vote. The following code checks whether the person can vote:

```python
age = 19
if age >= 18:
    print("You are old enough to vote!")
```

Python checks whether the value of `age` is greater than or equal to 18. It is, so it runs the indented call to `print()`:

```
You are old enough to vote!
```

Indentation plays the same role in `if` statements as it does in loops. All indented lines after an `if` statement run if the test passes, and the whole block is ignored if the test does not pass.

We can put as many lines of code as we want in the block that follows the `if` statement. Let's add another output line for a person who is old enough to vote, asking whether they are registered:

```python
age = 19
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
```

The conditional test passes. Because both calls to `print()` are indented, both lines are printed:

```
You are old enough to vote!
Have you registered to vote yet?
```

If the value of `age` were less than 18, this program would produce no output.
