# Exercise 4-5: Summing a Million
# Make a list of the numbers from one to one million, and then use min() and
# max() to make sure your list actually starts at one and ends at one million.
# Also use the sum() function to see how quickly Python can add a million
# numbers.

# Create a list of numbers from 1 to 1,000,000 using range() and list()
numbers = list(range(1, 1_000_001))

# Find and print the smallest number in the list
print(min(numbers))   # Output: 1

# Find and print the largest number in the list
print(max(numbers))   # Output: 1000000

# Calculate and print the sum of all the numbers in the list
print(sum(numbers))   # Output: 500000500000
