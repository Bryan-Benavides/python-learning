# List Comprehensions

The approach described earlier for generating the `squares` list consisted of using three or four lines of code. List comprehensions allow you to generate the same list in a single line of code. This construction combines the `for` loop and the creation of new elements in one line and automatically appends each new element. List comprehensions are not always taught to beginners, but I have included them here because you are likely to discover them as soon as you start looking at other people's code.

The following example creates the same list of square numbers we saw earlier, but it uses a list comprehension:

```python
squares = [value**2 for value in range(1, 11)]
print(squares)
```

To use this syntax, start with a descriptive name for the list, such as `squares` in this case. Next, open a set of square brackets and define the expression for the values you want to store in the new list. In this example, the expression is `value**2`, which raises the value to the second power. Then write a `for` loop to generate the numbers you will feed to the expression, and close the square brackets. The `for` loop in this example is `for value in range(1, 11)`, which feeds the values 1 through 10 into the expression `value**2`. Notice that we do not use a colon at the end of the `for` statement.

The result is the same list of square numbers we saw earlier:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

Writing your own list comprehensions takes practice, but you will find them useful once you become comfortable creating ordinary lists. When you are writing three or four lines of code to generate lists and it starts to feel repetitive, consider switching to list comprehensions.
