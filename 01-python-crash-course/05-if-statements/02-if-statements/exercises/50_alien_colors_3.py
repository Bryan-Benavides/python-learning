# Exercise 5-5: Alien Colors #3
# Turn the if-else chain from Exercise 5-4 into an if-elif-else chain.
# - If the alien is green, print a message telling the player that they have
#   earned 5 points.
# - If the alien is yellow, print a message telling the player that they have
#   earned 10 points.
# - If the alien is red, print a message telling the player that they have
#   earned 15 points.
# - Write three versions of this program, making sure each message is printed
#   for the appropriate alien color.

# Version 1: green alien
color_alien = 'green'

if color_alien == 'green':
    print("You have earned 5 points!")
elif color_alien == 'yellow':
    print("You have earned 10 points!")
else:
    print("You have earned 15 points!")

# Version 2: yellow alien
color_alien = 'yellow'

if color_alien == 'green':
    print("You have earned 5 points!")
elif color_alien == 'yellow':
    print("You have earned 10 points!")
elif color_alien == 'red':
    print("You have earned 15 points!")

# Version 3: red alien
color_alien = 'red'

if color_alien == 'green':
    print("You have earned 5 points!")
elif color_alien == 'yellow':
    print("You have earned 10 points!")
elif color_alien == 'red':
    print("You have earned 15 points!")

# Output:
# You have earned 5 points!
# You have earned 10 points!
# You have earned 15 points!
