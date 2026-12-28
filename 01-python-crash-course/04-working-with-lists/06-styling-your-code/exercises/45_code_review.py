# Exercise 4-15: Code Review
# Choose three of the programs you have written in this chapter and modify them
# to meet PEP 8 standards:
# - Use four spaces for each indentation level. Configure your text editor to
#   insert four spaces when you press Tab, if you haven't done so already.
# - Use less than 80 characters on each line, and configure your editor to show
#   a vertical guideline at the 80th character position.
# - Don't overuse blank lines in your program files.

# Program 1: Looping through an entire list
# Example 1: Loop through an entire list of magicians
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(magician)
# Output:
# alice
# david
# carolina

# Example 2: Use singular and plural names to make the loop easier to read
cats = ['whiskers', 'mittens', 'luna']
for cat in cats:
    print(cat.title())
# Output:
# Whiskers
# Mittens
# Luna

# Program 2: Simple statistics with a list of numbers
# Example 1: Find the minimum, maximum, and sum of a list of numbers
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits))   # Output: 0
print(max(digits))   # Output: 9
print(sum(digits))   # Output: 45

# Example 2: The same functions work with another list of numbers
numbers = [10, 20, 30, 40]
print(min(numbers))   # Output: 10
print(max(numbers))   # Output: 40
print(sum(numbers))   # Output: 100

# Program 3: Overwriting a tuple
# Example 1: Reassign a new tuple to the same variable
dimensions = (200, 50)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)
# Output:
# Original dimensions:
# 200
# 50
#
# Modified dimensions:
# 400
# 100
