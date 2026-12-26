# Exercise 4-1: Pizzas
# Think of at least three kinds of your favorite pizza. Store these pizza
# names in a list and use a for loop to print the name of each pizza.
# Modify your for loop to print a sentence using the name of the pizza instead
# of just the pizza name. For each pizza, you should have one line of output
# containing a simple statement like "I like pepperoni pizza."
# Add a line at the end of your program, outside the for loop, that states how
# much you like pizza. The output should consist of three or more lines about
# the pizzas you like and then an additional final sentence, such as
# "I love pizza!"

# Store three favorite pizzas in lowercase so .title() formats them nicely
pizzas = ['pepperoni', 'cheese', 'hawaiian']

# Print a sentence for each pizza using its name
for pizza in pizzas:
    print(f"I like {pizza.title()} pizza.")
# Output:
# I like Pepperoni pizza.
# I like Cheese pizza.
# I like Hawaiian pizza.

# Print a final sentence outside the loop
print("I really love pizza!")   # Output: I really love pizza!
