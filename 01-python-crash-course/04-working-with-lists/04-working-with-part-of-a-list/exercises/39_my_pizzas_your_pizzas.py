# Exercise 4-11: My Pizzas, Your Pizzas
# Start with the program from Exercise 4-1. Make a copy of the list of pizzas
# and call it friend_pizzas. Then do the following:
# - Add a new pizza to the original list.
# - Add a different pizza to the list friend_pizzas.
# - Prove that you have two separate lists. Print the message "My favorite
#   pizzas are:" and then use a for loop to print the first list. Print the
#   message "My friend's favorite pizzas are:" and then use a for loop to print
#   the second list. Make sure each new pizza is stored in the appropriate list.

# Start with the list of pizzas from Exercise 4-1
pizzas = ['pepperoni', 'cheese', 'hawaiian']

# Copy the list using a slice so both lists are separate
friend_pizzas = pizzas[:]

# Add a new pizza to the original list
pizzas.append('mushrooms')

# Add a different new pizza to the friend's list
friend_pizzas.append('margherita')

# Print each pizza in my list
print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)
# Output:
# My favorite pizzas are:
# pepperoni
# cheese
# hawaiian
# mushrooms

# Print each pizza in my friend's list
print("\nMy friend's favorite pizzas are:")
for friend_pizza in friend_pizzas:
    print(friend_pizza)
# Output:
#
# My friend's favorite pizzas are:
# pepperoni
# cheese
# hawaiian
# margherita
