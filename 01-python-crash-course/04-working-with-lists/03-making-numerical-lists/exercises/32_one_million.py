# Exercise 4-4: One Million
# Make a list of the numbers from one to one million, and then use a for loop
# to print the numbers. (If the output takes too long, stop it by pressing
# Ctrl-C or closing the output window.)

# Create a list of numbers from 1 to 1,000,000
numbers = list(range(1, 1_000_001))

# Loop through the list and print each number
for number in numbers:
    print(number)
# Output: 1, 2, 3, ..., 1000000 (each number on its own line)
