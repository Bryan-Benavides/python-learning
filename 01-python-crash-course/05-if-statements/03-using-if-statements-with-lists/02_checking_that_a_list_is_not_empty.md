# Checking That a List Is Not Empty

We've taken for granted something about all the lists we've worked with so far: that they contained at least one item. Soon we'll let users supply the information stored in a list, so we can no longer assume the list contains items every time a loop runs. In this situation, it's useful to check whether a list is empty before running a `for` loop.

As an example, let's check whether the list of ingredients is empty before making the pizza. If the list is empty, we'll address the user to make sure they want a plain pizza. If the list is not empty, we'll make the pizza as in the previous examples:

```python
requested_toppings = []
if requested_toppings:
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}.")
    print("\nFinished making your pizza!")
else:
    print("Are you sure you want a plain pizza?")
```

In this case, we'll start with an empty list of ingredients. Instead of jumping into the `for` loop, we do a quick check. When you use the name of a list in an `if` statement, Python returns `True` if the list contains at least one item; an empty list will evaluate to `False`. If `requested_toppings` passes the conditional test, we'll run the same `for` loop we used in the previous example. If the conditional test fails, we'll print a message asking the user whether they really want a plain pizza with no ingredients.

The list is empty in this case, so the output is the question for the user:

```
Are you sure you want a plain pizza?
```

If the list is not empty, the output will show all requested ingredients added to the pizza.
