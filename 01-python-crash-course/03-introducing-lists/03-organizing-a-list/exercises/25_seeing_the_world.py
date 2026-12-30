# Exercise 3-8: Seeing the World
# Think of at least five places in the world you would like to visit.
# Store the locations in a list. Make sure the list is not in alphabetical
# order.
# Print your list in its original order. Do not worry about printing it
# neatly; just print it as a raw Python list.
# Use sorted() to print your list in alphabetical order without modifying
# the actual list.
# Show that your list is still in its original order by printing it.
# Use sorted() to print your list in reverse alphabetical order without
# changing the order of the original list.
# Show that your list is still in its original order by printing it again.
# Use reverse() to change the order of your list. Print the list to show
# that its order has changed.
# Use reverse() to change the order of your list again. Print the list to
# show it is back to its original order.
# Use sort() to change your list so it is stored in alphabetical order.
# Print the list to show that its order has changed.
# Use sort() to change your list so it is stored in reverse alphabetical
# order. Print the list to show that its order has changed.

# Define the list of places (lowercase values so sorting works as expected)
places = ['camp nou', 'hamburg', 'camino de santiago', 'new york', 'miami', 'tokyo']

# Print the list in its original order
print(places)

# Use sorted() to display the list in alphabetical order without changing it
print(sorted(places))

# Confirm the list is still in its original order
print(places)

# Use sorted() with reverse=True to display the list in reverse alphabetical
# order without changing the original list
print(sorted(places, reverse=True))

# Confirm the list is still in its original order
print(places)

# Use reverse() to reverse the order of the list permanently, then print it
places.reverse()
print(places)

# Use reverse() again to return the list to its original order
places.reverse()
print(places)

# Use sort() to store the list permanently in alphabetical order
places.sort()
print(places)

# Use sort(reverse=True) to store the list permanently in reverse alphabetical order
places.sort(reverse=True)
print(places)

# Output:
# ['camp nou', 'hamburg', 'camino de santiago', 'new york', 'miami', 'tokyo']
# ['camino de santiago', 'camp nou', 'hamburg', 'miami', 'new york', 'tokyo']
# ['camp nou', 'hamburg', 'camino de santiago', 'new york', 'miami', 'tokyo']
# ['tokyo', 'new york', 'miami', 'hamburg', 'camp nou', 'camino de santiago']
# ['camp nou', 'hamburg', 'camino de santiago', 'new york', 'miami', 'tokyo']
# ['tokyo', 'miami', 'new york', 'camino de santiago', 'hamburg', 'camp nou']
# ['camp nou', 'hamburg', 'camino de santiago', 'new york', 'miami', 'tokyo']
# ['camino de santiago', 'camp nou', 'hamburg', 'miami', 'new york', 'tokyo']
# ['tokyo', 'new york', 'miami', 'hamburg', 'camp nou', 'camino de santiago']
