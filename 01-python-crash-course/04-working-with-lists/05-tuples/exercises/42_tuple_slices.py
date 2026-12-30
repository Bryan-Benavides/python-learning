# Extra Exercise: Tuple Slices
# Think of at least six places you would like to visit and store them in a
# tuple. Use a for loop to print each place. Then use slices to print the first
# two places, the two places in the middle, and the last two places.

# Store six places to visit in a tuple
places = (
    'camp nou', 'hamburg', 'camino de santiago',
    'new york', 'miami', 'tokyo'
)

# Print each place using a for loop
for place in places:
    print(place)

# Print slices for the first two, middle two, and last two places
print(places[0:2])
print(places[2:4])
print(places[-2:])

# Output:
# camp nou
# hamburg
# camino de santiago
# new york
# miami
# tokyo
# ('camp nou', 'hamburg')
# ('camino de santiago', 'new york')
# ('miami', 'tokyo')
