# Exercise 5-4: Alien Colors #2
# Choose a color for an alien as in Exercise 5-3 and write an if-else chain.
# - If the alien's color is green, print a message telling the player that
#   they have earned 5 points for shooting the alien.
# - If the alien's color is not green, print a statement telling the player
#   that they just earned 10 points.
# - Write one version of this program that runs the if block and another that
#   runs the else block.

# Assign 'white'; it is not 'green', so the first version runs the else block
color_alien = 'white'

# First version: the if test is False and the else block runs
if color_alien == 'green':
    print("You have earned 5 points!")
else:  # Print a message if the previous condition is False.
    print("You have earned 10 points!")

color_alien = 'green'

# Second version: the if test is True and the else block is skipped
if color_alien == 'green':
    print("You have earned 5 points!")
else:  # Print a message if the previous condition is False.
    print("You have earned 10 points!")

# Output:
# You have earned 10 points!
# You have earned 5 points!
