# Exercise 5-10: Checking Usernames
# Do the following to create a program that simulates how websites ensure
# that everyone has a unique username.
# - Make a list of five or more usernames called current_users.
# - Make another list of five usernames called new_users. Make sure one or
#   two of the new usernames are also in the current_users list.
# - Loop through the new_users list to see if each new username has already
#   been used. If it has, print a message saying the user will have to enter
#   another username. If a username has not been used, print a message
#   saying that the username is available.
# - Make sure your comparison is case insensitive. If 'Juan' has been used,
#   'JUAN' should not be accepted. (To do this, you'll need a copy of
#   current_users with the lowercase version of all existing users).

# Define the current users and the new users trying to register.
current_users = ['john', 'scott', 'logan', 'charles', 'Logan']
new_users = ['stark', 'banner', 'peter', 'Charles', 'logan']

# Make a lowercase copy of current_users for case-insensitive comparison.
current_users_lower = [user.lower() for user in current_users]

# Check whether each new username has already been taken.
for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print("This username already exists, you must enter another one.")
    else:
        print("The username is available.")

# Output:
# The username is available.
# The username is available.
# The username is available.
# This username already exists, you must enter another one.
# This username already exists, you must enter another one.
