# Omitting the else Block

Python does not require an `else` block at the end of an `if-elif` chain. Sometimes this block is useful; other times it is clearer to use an additional `elif` statement that catches the specific condition of interest:

```python
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20
print(f"Your admission cost is ${price}.")
```

Output:

```
Your admission cost is $25.
```

The final `elif` block assigns a price of 20 dollars when the person is 65 or older, which is a bit clearer than the general `else` block. With this change, every block of code must pass a specific test in order to run.

The `else` block is a catchall statement. It matches any condition that was not matched by a specific `if` or `elif` test, and that can sometimes include invalid or malicious data. If you have a specific final condition you want to test, consider using a final `elif` block and omitting the `else` block. As a result, you will have more confidence that your code will run only under the correct conditions.
