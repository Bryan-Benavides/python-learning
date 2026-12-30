# Exercise 5-8: Hello, Admin
# Create a list of five or more usernames, including the name 'admin'.
# Imagine you are writing code that will print a message for each user when
# they log in to a website. Loop through the list and print a greeting for
# each user:
# - If the username is 'admin', print a special greeting, such as "Hello,
#   admin, would you like to see a status report?".
# - Otherwise, print a generic greeting, such as "Hello, Juan, thank you
#   for logging in again".

users = ['john', 'scott', 'logan', 'charles', 'admin']

for user in users:
    if user == 'admin':
        print(f"Hola {user}, quieres ver un informe de estado?.")
    else:
        print(f"Hola {user.title()}, gracias por volver a entrar.")
