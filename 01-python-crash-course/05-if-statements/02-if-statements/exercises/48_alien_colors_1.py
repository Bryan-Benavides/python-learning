# Exercise 5-3: Alien Colors #1
# Imagine an alien was just shot down in a game. Create a variable called
# color_alien and assign it a value of 'green', 'yellow', or 'red'.
# - Write an if statement to check whether the alien's color is green. If it
#   is, print a message telling the player that they have earned 5 points.
# - Write one version of this program that passes the if test and another that
#   fails. (The version that fails the test will have no output).

# Assign 'green' so the first if test passes
color_alien = 'green'

# This test passes and prints the message
if color_alien == 'green':
    print("You have earned 5 points!")

# This test fails because the alien is not red, so it prints nothing
if color_alien == 'red':
    print("You have earned 5 points!")

# Output:
# You have earned 5 points!
