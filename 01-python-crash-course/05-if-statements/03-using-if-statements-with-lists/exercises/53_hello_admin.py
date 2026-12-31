# Exercise 5-8: Hello, Admin
# Create a list of five or more usernames, including the name 'admin'.
# Imagine you are writing code that will print a message for each user when
# they log in to a website. Loop through the list and print a greeting for
# each user:
# - If the username is 'admin', print a special greeting, such as "Hello,
#   admin, would you like to see a status report?".
# - Otherwise, print a generic greeting, such as "Hello, Juan, thank you
#   for logging in again".

# Create a list of five or more usernames, including 'admin'.
users = ['john', 'scott', 'logan', 'charles', 'admin']

# Loop through the list and print a greeting for each user.
for user in users:
    if user == 'admin':
        print(f"Hello {user}, would you like to see a status report?")
    else:
        print(f"Hello {user.title()}, thank you for logging in again.")

# Output:
# Hello John, thank you for logging in again.
# Hello Scott, thank you for logging in again.
# Hello Logan, thank you for logging in again.
# Hello Charles, thank you for logging in again.
# Hello admin, would you like to see a status report?
