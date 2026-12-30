# The if-elif-else Chain

Often you will need to test more than two possible situations, and to evaluate them you can use Python's `if-elif-else` syntax. Python runs only one block in an `if-elif-else` chain. It runs each conditional test in order until one passes. When a test passes, the code associated with that test runs, and Python skips the rest of the tests.

Many real-world situations involve more than two conditions. Think, for example, of an amusement park that charges different rates depending on age:

- Admission is free for people younger than 4.
- People between 4 and 18 years old pay 25 dollars.
- From age 18 onward, admission costs 40 dollars.

How can we use an `if` statement to determine a person's admission price? The following code checks which age group a person belongs to and prints a message with the admission price:

```python
age = 12
if age < 4:
    print("Your admission cost is $0.")
elif age < 18:
    print("Your admission cost is $25.")
else:
    print("Your admission cost is $40.")
```

Output:

```
Your admission cost is $25.
```

The `if` test checks whether the person is younger than 4. If the test passes, the corresponding message appears and Python skips the rest of the tests. The `elif` line is actually another `if` test, which runs only if the previous one fails. At this point in the chain, we know the person is at least 4 years old because the first test failed. If the person is younger than 18, the corresponding message is printed and Python skips the `else` block. If the `if` and `elif` tests fail, Python runs the code in the `else` block. In this example, the `if` test evaluates to `False`, so its block of code does not run. However, the second test evaluates to `True` (12 is less than 18), so its code runs. The output is a sentence that tells the user the price of admission:

```
Your admission cost is $25.
```

Any age over 17 would make the first two tests fail, and in that case the `else` block would run, showing an admission price of 40 dollars.

Instead of printing the admission price inside each `if-elif-else` block, it is more concise to set only the price inside the `if-elif-else` chain and use a single `print()` call that runs after the chain has been evaluated:

```python
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
else:
    price = 40
print(f"Your admission cost is ${price}.")
```

The indented lines set the value of `price` according to the person's age, as in the previous example. Once the price is determined by the `if-elif-else` chain, an independent, unindented call to `print()` uses that value to display a message telling the person the price of their admission.

This code produces the same output as the previous example, but the purpose of the `if-elif-else` chain is more limited. Instead of determining a price and displaying a message, it only determines the admission price. Besides being more efficient, this revised code is easier to modify than the original approach. To change the text of the output message, you would only have to change one `print()` call instead of three separate ones.
