# Exercise 6-2: Favorite Numbers
# Use a dictionary to store people's favorite numbers. Think of five names
# and use them as keys in your dictionary. Think of a favorite number for
# each person and store it as a value in your dictionary. Print each
# person's name and their favorite number. To make it more fun, you can ask
# your friends to get real data for your program.

# Define a dictionary with 5 key-value pairs that contain each person's name
# and their favorite number.
favorite_numbers = {
    'wilberth': 4,
    'pablo': 7,
    'mick': 4,
    'gerald': 3,
    'mauricio': 7,
}

# Print each person's name and favorite number by accessing the dictionary
# keys.
print(f"Wilberth's favorite number is: {favorite_numbers['wilberth']}")
print(f"Pablo's favorite number is: {favorite_numbers['pablo']}")
print(f"Mick's favorite number is: {favorite_numbers['mick']}")
print(f"Gerald's favorite number is: {favorite_numbers['gerald']}")
print(f"Mauricio's favorite number is: {favorite_numbers['mauricio']}")

# Output:
# Wilberth's favorite number is: 4
# Pablo's favorite number is: 7
# Mick's favorite number is: 4
# Gerald's favorite number is: 3
# Mauricio's favorite number is: 7
