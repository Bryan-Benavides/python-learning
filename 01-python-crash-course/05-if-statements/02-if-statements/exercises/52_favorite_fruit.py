# Exercise 5-7: Favorite Fruit
# Make a list of your favorite fruits and write a series of independent if
# statements that check for certain fruits in your list.
# - Make a list of your favorite fruits and call it favorite_fruits.
# - Write five if statements. Each should check whether a certain fruit is in
#   your list. If it is, the if block should print a message such as "You
#   really like bananas!".

# Five favorite fruits to check
favorite_fruits = [
    'banana', 'green apple', 'watermelon', 'pineapple', 'strawberry'
]

# Each if statement checks for one fruit independently
if 'banana' in favorite_fruits:
    print("You really like bananas!\n")
if 'green apple' in favorite_fruits:
    print("You really like green apples!\n")
if 'watermelon' in favorite_fruits:
    print("You really like watermelons!\n")
if 'pineapple' in favorite_fruits:
    print("You really like pineapples!\n")
if 'strawberry' in favorite_fruits:
    print("You really like strawberries!")

# Output:
# You really like bananas!
#
# You really like green apples!
#
# You really like watermelons!
#
# You really like pineapples!
#
# You really like strawberries.
