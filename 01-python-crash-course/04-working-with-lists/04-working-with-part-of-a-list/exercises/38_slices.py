# Exercise 4-10: Slices
# Start with one of the programs you wrote in this chapter and add several lines
# at the end that do the following:
# - Print the message "These are the first three items in the list:" Then use
#   a slice to print the first three items from that program's list.
# - Print the message "These three items are in the middle of the list:" Then
#   use a slice to print the three items from the middle of the list.
# - Print the message "These are the last three items in the list:" Then use a
#   slice to print the last three items in the list.

# Use the list of players from the chapter
players = ['charles', 'martina', 'michael', 'florence', 'eli']

# Print the first three players using a slice
print("These are the first three items in the list:")
print(players[0:3])

# Print the three players in the middle using a slice
print("\nThese three items are in the middle of the list:")
print(players[1:4])

# Print the last three players using a slice
print("\nThese are the last three items in the list:")
print(players[-3:])
# Output:
# These are the first three items in the list:
# ['charles', 'martina', 'michael']
#
# These three items are in the middle of the list:
# ['martina', 'michael', 'florence']
#
# These are the last three items in the list:
# ['michael', 'florence', 'eli']
