# Exercise 5-2: More Conditional Tests
# You don't have to limit the number of conditional tests to ten. If you want
# to try more comparisons, write more tests and add them to this file. Have at
# least one True and one False result for each of the following:
# - Tests for equality and inequality with strings.
# - Tests using the lower() method.
# - Numerical tests involving equality and inequality, greater than and less
#   than, greater than or equal to, and less than or equal to.
# - Tests using the and keyword and the or keyword.
# - Test whether an item is in a list.
# - Test whether an item is not in a list.

# Tests for equality and inequality with strings
cat = 'john'

print("Is cat == 'john'? I predict True.")
print(cat == 'john')

print("\nIs cat != 'john'? I predict False.")
print(cat != 'john')

# Tests using the lower() method
dog = 'Canelo'
print("\nIs dog == 'canelo'? I predict True.")
print(dog.lower() == 'canelo')

print("\nIs dog == 'firulais'? I predict False.")
print(dog.lower() == 'firulais')

# Numerical comparisons
number = 20

print("\nIs number == 20? I predict True.")
print(number == 20)

print("\nIs number == 15? I predict False.")
print(number == 15)

print("\nIs number != 15? I predict True.")
print(number != 15)

print("\nIs number != 20? I predict False.")
print(number != 20)

print("\nIs number > 10? I predict True.")
print(number > 10)

print("\nIs number > 50? I predict False.")
print(number > 50)

print("\nIs number >= 20? I predict True.")
print(number >= 20)

print("\nIs number >= 40? I predict False.")
print(number >= 40)

print("\nIs number < 100? I predict True.")
print(number < 100)

print("\nIs number < 5? I predict False.")
print(number < 5)

print("\nIs number <= 20? I predict True.")
print(number <= 20)

print("\nIs number <= 10? I predict False.")
print(number <= 10)

# Tests using the and keyword
fruit_1 = 'apple'
fruit_2 = 'watermelon'
print("\nIs fruit_1 == 'apple' and fruit_2 == 'watermelon'? I predict True.")
print((fruit_1 == 'apple') and (fruit_2 == 'watermelon'))

fruit_1 = 'banana'
fruit_2 = 'watermelon'
print("\nIs fruit_1 == 'apple' and fruit_2 == 'watermelon'? I predict False.")
print((fruit_1 == 'apple') and (fruit_2 == 'watermelon'))

# Tests using the or keyword
fruit_1 = 'watermelon'
fruit_2 = 'banana'
print("\nIs fruit_1 == 'apple' or fruit_2 == 'banana'? I predict True.")
print((fruit_1 == 'apple') or (fruit_2 == 'banana'))

fruit_1 = 'watermelon'
fruit_2 = 'pineapple'
print("\nIs fruit_1 == 'apple' or fruit_2 == 'banana'? I predict False.")
print((fruit_1 == 'apple') or (fruit_2 == 'banana'))

# Test whether an item is in a list
food_menu = ['white rice', 'pork', 'spaghetti']

print("\nIs 'white rice' in food_menu? I predict True.")
print('white rice' in food_menu)

print("\nIs 'red beans' in food_menu? I predict False.")
print('red beans' in food_menu)

# Test whether an item is not in a list
print("\nIs 'roast chicken' not in food_menu? I predict True.")
print('roast chicken' not in food_menu)

print("\nIs 'pork' not in food_menu? I predict False.")
print('pork' not in food_menu)

# Output:
# Is cat == 'john'? I predict True.
# True
#
# Is cat != 'john'? I predict False.
# False
#
# Is dog == 'canelo'? I predict True.
# True
#
# Is dog == 'firulais'? I predict False.
# False
#
# Is number == 20? I predict True.
# True
#
# Is number == 15? I predict False.
# False
#
# Is number != 15? I predict True.
# True
#
# Is number != 20? I predict False.
# False
#
# Is number > 10? I predict True.
# True
#
# Is number > 50? I predict False.
# False
#
# Is number >= 20? I predict True.
# True
#
# Is number >= 40? I predict False.
# False
#
# Is number < 100? I predict True.
# True
#
# Is number < 5? I predict False.
# False
#
# Is number <= 20? I predict True.
# True
#
# Is number <= 10? I predict False.
# False
#
# Is fruit_1 == 'apple' and fruit_2 == 'watermelon'? I predict True.
# True
#
# Is fruit_1 == 'apple' and fruit_2 == 'watermelon'? I predict False.
# False
#
# Is fruit_1 == 'apple' or fruit_2 == 'banana'? I predict True.
# True
#
# Is fruit_1 == 'apple' or fruit_2 == 'banana'? I predict False.
# False
#
# Is 'white rice' in food_menu? I predict True.
# True
#
# Is 'red beans' in food_menu? I predict False.
# False
#
# Is 'roast chicken' not in food_menu? I predict True.
# True
#
# Is 'pork' not in food_menu? I predict False.
# False
