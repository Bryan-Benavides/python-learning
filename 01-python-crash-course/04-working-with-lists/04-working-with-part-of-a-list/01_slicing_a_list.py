# Example 1: Slice from index 0 up to, but not including, index 3
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:3])
# Output:
# ['charles', 'martina', 'michael']

# Example 2: Slice from index 1 up to, but not including, index 4
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[1:4])
# Output:
# ['martina', 'michael', 'florence']

# Example 3: Omitting the first index starts at the beginning of the list
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[:4])
# Output:
# ['charles', 'martina', 'michael', 'florence']

# Example 4: Omitting the second index goes to the end of the list
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[2:])
# Output:
# ['michael', 'florence', 'eli']

# Example 5: A negative index counts from the end of the list
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[-3:])
# Output:
# ['michael', 'florence', 'eli']

# Example 6: The optional third value is the step between elements
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:5:2])
# Output:
# ['charles', 'michael', 'eli']
