# Exercise 5-1: Conditional Tests
# Write a series of conditional tests. Print a statement describing each test
# and your prediction for the results. Your code should look something like
# this:
#   car = 'subaru'
#   print("Is car == 'subaru'? I predict True.")
#   print(car == 'subaru')
#   print("\nIs car == 'audi'? I predict False.")
#   print(car == 'audi')
# - Look closely at your results, and make sure you understand why each line
#   evaluates to True or False.
# - Create at least 10 tests. Have at least 5 tests evaluate to True and
#   another 5 tests evaluate to False.

# Each pair prints a prediction followed by the actual Boolean result

# String equality tests with car
car = 'porsche'
print("Is car == 'porsche'? I predict True.")
print(car == 'porsche')

print("\nIs car == 'honda'? I predict False.")
print(car == 'honda')

# String equality tests with motorcycle
motorcycle = 'honda'
print("\nIs motorcycle == 'honda'? I predict True.")
print(motorcycle == 'honda')

print("\nIs motorcycle == 'suzuki'? I predict False.")
print(motorcycle == 'suzuki')

# String equality tests with football_player
football_player = 'messi'
print("\nIs football_player == 'messi'? I predict True.")
print(football_player == 'messi')

print("\nIs football_player == 'CR7'? I predict False.")
print(football_player == 'CR7')

# Case-sensitive string equality tests with country
country = 'Argentina'
print("\nIs country == 'Argentina'? I predict True.")
print(country == 'Argentina')

print("\nIs country == 'ARGENTINA'? I predict False.")
print(country == 'ARGENTINA')

# String equality tests with language
language = 'English'
print("\nIs language == 'English'? I predict True.")
print(language == 'English')

print("\nIs language == 'Spanish'? I predict False.")
print(language == 'Spanish')

# Output:
# Is car == 'porsche'? I predict True.
# True
#
# Is car == 'honda'? I predict False.
# False
#
# Is motorcycle == 'honda'? I predict True.
# True
#
# Is motorcycle == 'suzuki'? I predict False.
# False
#
# Is football_player == 'messi'? I predict True.
# True
#
# Is football_player == 'CR7'? I predict False.
# False
#
# Is country == 'Argentina'? I predict True.
# True
#
# Is country == 'ARGENTINA'? I predict False.
# False
#
# Is language == 'English'? I predict True.
# True
#
# Is language == 'Spanish'? I predict False.
# False
