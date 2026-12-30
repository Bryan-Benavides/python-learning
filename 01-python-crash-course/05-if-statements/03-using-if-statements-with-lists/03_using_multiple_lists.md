# Using Multiple Lists

People ask for all kinds of things, especially when it comes to pizza toppings. What if a customer wants french fries on their pizza? We can use lists and `if` statements to make sure the input makes sense before acting on it.

We need to be careful about unusual ingredient requests before making a pizza. The following code defines two lists. The first is a list of the ingredients available at the pizzeria and the second is a list of the ones the customer has ordered. In this case, each item in `requested_toppings` is checked against the list of available ingredients before being added to the pizza:

```python
available_toppings = ['mushrooms', 'olives', 'green peppers',
                      'pepperoni', 'pineapple', 'extra cheese']
requested_toppings = ['mushrooms', 'french fries', 'extra cheese']
for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")
print("\nFinished making your pizza!")
```

First, we define a list of ingredients available at this pizzeria. Note that it could be a tuple if the pizzeria had a stable selection of ingredients. Next, we make a list of the ingredients the customer has ordered. Notice the strange request for french fries (`'french fries'`) as a topping in this example. Next, we loop through the list of requested ingredients. Inside the loop, we first check whether each requested ingredient is in the list of available ingredients. If it is, we add it to the pizza. If the requested ingredient is not in the list of available ingredients, the `else` block will run, which prints a message informing the user of the ingredients that are not available.

This syntax produces clean and informative output:

```
Adding mushrooms.
Sorry, we don't have french fries.
Adding extra cheese.

Finished making your pizza!
```

With just a few lines of code, we've handled a real-world situation quite effectively!
