# Detecting Special Items

This chapter started with a simple example showing how to handle a special value `'bmw'`, which had to be printed in a different format from the rest of the values in the list. Now that you have some basic knowledge of conditional tests and `if` statements, let's focus on how you can detect special values in a list to handle them properly.

Let's continue with the pizzeria example. The pizzeria displays a message each time an ingredient is added to a pizza while it is being prepared. The code for this action can be written very efficiently by making a list of the ingredients the customer has ordered and using a loop to announce them as they are added to the pizza:

```python
requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']
for requested_topping in requested_toppings:
    print(f"Adding {requested_topping}.")
print("\nFinished making your pizza!")
```

The output is simple because this code is just a `for` loop:

```
Adding mushrooms.
Adding green peppers.
Adding extra cheese.

Finished making your pizza!
```

But what would happen if the pizzeria ran out of green peppers? An `if` statement inside the `for` loop can handle this situation properly:

```python
requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']
for requested_topping in requested_toppings:
    if requested_topping == 'green peppers':
        print("Sorry, we are out of green peppers right now.")
    else:
        print(f"Adding {requested_topping}.")
print("\nFinished making your pizza!")
```

In this case, we check each requested item before adding it to the pizza. The `if` statement checks whether the person has ordered green peppers. If so, a message is displayed informing them why it cannot be. The `else` block ensures that all other ingredients are added to the pizza.

The output shows that all the ingredients have been handled well.

```
Adding mushrooms.
Sorry, we are out of green peppers right now.
Adding extra cheese.

Finished making your pizza!
```
