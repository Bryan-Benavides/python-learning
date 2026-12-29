# Checking Whether a Value Is in a List

Sometimes it is important to check whether a list contains a particular value before taking an action. For example, you might need to check whether a username already exists in a list of current users before registering someone on a website, or check whether a submitted location is already in a list of known locations.

The keyword `in` checks whether a value appears in a list. It returns `True` if the value is found and `False` if it is not:

```python
requested_toppings = ['mushrooms', 'onions', 'pineapple']
print('mushrooms' in requested_toppings)
print('pepperoni' in requested_toppings)
```

Output:

```
True
False
```

You can use `in` in an `if` statement to run code only when a value belongs to a list:

```python
requested_toppings = ['mushrooms', 'onions', 'pineapple']
topping = 'mushrooms'
if topping in requested_toppings:
    print(f"Adding {topping}.")
```

Output:

```
Adding mushrooms.
```
