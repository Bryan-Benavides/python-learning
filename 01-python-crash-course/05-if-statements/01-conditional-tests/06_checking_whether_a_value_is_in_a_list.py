# Example 1: Check whether a value is in a list
requested_toppings = ['mushrooms', 'onions', 'pineapple']
print('mushrooms' in requested_toppings)   # Output: True
print('pepperoni' in requested_toppings)   # Output: False

# Example 2: Use in with an if statement
topping = 'mushrooms'
if topping in requested_toppings:
    print(f"Adding {topping}.")
# Output:
# Adding mushrooms.
