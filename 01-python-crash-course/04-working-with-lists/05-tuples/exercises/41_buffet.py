# Exercise 4-13: Buffet
# A buffet-style restaurant offers only five basic foods. Think of five simple
# foods and store them in a tuple.
# - Use a for loop to print each food the restaurant offers.
# - Try to modify one of the items and make sure that Python rejects the
#   change.
# - The restaurant changes its menu, replacing two of the items with different
#   foods. Add a line that rewrites the tuple and then use a for loop to print
#   each of the items on the revised menu.

# Print the original menu
print("Original food menu:")
foods = (
    'grilled beef', 'roasted chicken', 'white rice',
    'vegetable soup', 'bread'
)
for food in foods:
    print(food)

# Trying to modify an item raises TypeError because tuples are immutable.
# foods[0] = 'pork chop'  # Uncomment to test the error.

# Replace two items by assigning a new tuple, then print the revised menu
print("\nRevised food menu:")
foods = (
    'grilled beef', 'meat strips', 'white rice',
    'vegetable soup', 'pork tenderloin'
)
for food in foods:
    print(food)

# Output:
# Original food menu:
# grilled beef
# roasted chicken
# white rice
# vegetable soup
# bread
#
# Revised food menu:
# grilled beef
# meat strips
# white rice
# vegetable soup
# pork tenderloin
