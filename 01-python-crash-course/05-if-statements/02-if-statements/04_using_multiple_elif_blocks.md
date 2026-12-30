# Using Multiple elif Blocks

We can use as many `elif` blocks as we want in our code. For example, if the amusement park were to implement a discount for senior citizens, we could add another test to determine whether the discount applies to someone. Suppose people 65 or older pay half the regular admission price, or 20 dollars:

```python
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission cost is ${price}.")
```

Output:

```
Your admission cost is $25.
```

Most of this code does not change. The second `elif` block now checks whether a person is younger than 65 before assigning the full admission price of 40 dollars. Notice that we need to change the value assigned in the `else` block to 20 dollars because the only people who reach that block are 65 or older.
