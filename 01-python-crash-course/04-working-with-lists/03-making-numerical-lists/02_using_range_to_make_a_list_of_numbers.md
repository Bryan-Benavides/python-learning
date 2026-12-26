# Using `range()` to Make a List of Numbers

If you want to make a list of numbers, you can convert the results of `range()` directly into a list using the `list()` function. When you wrap a call to `range()` in `list()`, the output is a list of numbers.

In the example from the previous section, we only printed a series of numbers. We can use `list()` to convert that same set into a list:

```python
numbers = list(range(1, 6))
print(numbers)
```

This is the result:

```
[1, 2, 3, 4, 5]
```

We can also use the `range()` function to tell Python to skip numbers in a given range. If you pass a third argument to the function, Python uses that value as the step size when generating numbers.

The following example makes a list of even numbers from 0 to 10:

```python
even_numbers = list(range(2, 11, 2))
print(even_numbers)
```

In this example, the `range()` function starts with the value 2 and adds 2 to that value. It adds 2 repeatedly until it reaches or exceeds the final value, 11, and produces this result:

```
[2, 4, 6, 8, 10]
```

You can create almost any set of numbers you want using the `range()` function. For example, think about how you could make a list of the first 10 square numbers (that is, the square of each integer from 1 to 10). In Python, two asterisks (`**`) represent exponents. Here is how we would put the first 10 square numbers into a list:

```python
squares = []
for value in range(1, 11):
    square = value ** 2
    squares.append(square)
print(squares)
```

We start with a list called `squares`. Next, we tell Python to loop through each value from 1 to 10 using the `range()` function. Inside the loop, the current value is raised to the second power and assigned to the variable `square`. Each new value of `square` is attached to the `squares` list. Finally, when the loop has finished running, the list of squares is printed:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

To write this code more concisely, omit the temporary variable `square` and attach each new value directly to the list:

```python
squares = []
for value in range(1, 11):
    squares.append(value ** 2)
print(squares)
```

This line of code does the same thing as the lines inside the loop in the previous list. Each value in the loop is raised to the second power and added immediately to the list of squares.

You can use either of these approaches when creating more complex lists. Sometimes using a temporary variable makes the code easier to read; other times it makes the code unnecessarily long. Focus first on writing code you can understand clearly and that does what you want it to do. Later you can look into more efficient approaches as you review your code.
