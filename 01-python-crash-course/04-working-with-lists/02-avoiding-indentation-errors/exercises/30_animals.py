# Exercise 4-2: Animals
# Think of at least three different animals that have a common characteristic.
# Store the names of these animals in a list and use a for loop to print the
# name of each animal.
# Modify your program to print a sentence about each animal, such as "A dog
# would make a great pet."
# Add a line at the end of your program stating what these animals have in
# common. You could print a sentence such as "Any of these animals would make
# a great pet!"

# Store five animals that share a common characteristic: they are all felines
animals = ['tiger', 'lion', 'puma', 'cheetah', 'leopard']

# Print a sentence about each animal
for animal in animals:
    print(f"The {animal.title()} is a feline.")
# Output:
# The Tiger is a feline.
# The Lion is a feline.
# The Puma is a feline.
# The Cheetah is a feline.
# The Leopard is a feline.

# Print a final sentence outside the loop stating what they have in common
print("All of these animals are large feline predators.")   # Output: All of these animals are large feline predators.
