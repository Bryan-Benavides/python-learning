# Exercise 5-9: No Users
# Add an if test to hello_admin.py from the previous exercise to make sure
# the list is not empty.
# - If the list is empty, print the message "We need to find some users!".
# - Remove all of the usernames from the list and make sure the correct
#   message is printed.

users = []

if users:
    for user in users:
        if user == 'admin':
            print(f"Hola {user}, quieres ver un informe de estado?.")
        else:
            print(f"Hola {user.title()}, gracias por volver a entrar.")
else:
    print("Necesitamos encontrar algun usuario!")
