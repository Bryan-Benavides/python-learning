# Exercise 5-9: No Users
# Add an if test to hello_admin.py from the previous exercise to make sure
# the list is not empty.
# - If the list is empty, print the message "We need to find some users!".
# - Remove all of the usernames from the list and make sure the correct
#   message is printed.

# Define an empty list of usernames.
users = []

# Check that the list is not empty before looping through it.
if users:
    for user in users:
        if user == 'admin':
            print(f"Hello {user}, would you like to see a status report?")
        else:
            print(f"Hello {user.title()}, thank you for logging in again.")
else:
    print("We need to find some users!")

# Output:
# We need to find some users!
