# Exercise 3-7: Shrinking Guest List
# You just found out that your new dinner table will not arrive in time
# for dinner, and you have space for only two guests.
# Start with your program from Exercise 3-6. Add a new line that prints a
# message saying that you can invite only two people for dinner.
# Use pop() to remove guests from your list one at a time until only two
# names remain. Each time you pop a name from your list, print a message to
# that person letting them know you are sorry you cannot invite them to
# dinner.
# Print a message to each of the two people still on your list, letting
# them know they are still invited.
# Use del to remove the last two names from your list, so you have an empty
# list. Print your list to make sure you actually have an empty list at the
# end of your program.

# Guest list (lowercase names so .title() formats them nicely)
guests = ['dad', 'mom', 'messi', 'pedri']

# First set of invitations
print(f"Hi {guests[0].title()}, I'm inviting you to dinner tonight. I hope you can make it.\n")  # Dad
print(f"Hi {guests[1].title()}, I'm inviting you to dinner tonight. I hope you don't miss it.\n")  # Mom
print(f"Hello, I hope everything is going well, {guests[2].title()}. I'm inviting you to dinner; it's my dream. I hope you can make it.\n")  # Messi
print(f"Hello, how are you, {guests[3].title()}? I'm inviting you to dinner at my house, for Barca's sixth Champions League title. I hope you can make it.\n")  # Pedri

# Announce the bigger table
print("I found a bigger table, so I'm going to invite more people.\n")

# Add three new guests
guests.insert(0, 'lamine')       # Beginning of the list
guests.insert(3, 'rodri')        # Middle of the list
guests.append('dani olmo')       # End of the list

# New set of invitations for all seven guests
print(f"Hello, how are you, {guests[0].title()}? I'm inviting you to dinner at my house tonight, champ.\n")  # Lamine
print(f"Hi {guests[1].title()}, I'm inviting you to dinner tonight. I hope you can make it.\n")  # Dad
print(f"Hi {guests[2].title()}, I'm inviting you to dinner tonight. I hope you don't miss it.\n")  # Mom
print(f"Hello, I hope everything is going well, {guests[3].title()}. I'm inviting you to dinner at my house tonight, champ.\n")  # Rodri
print(f"Hello, I hope everything is going well, {guests[4].title()}. I'm inviting you to dinner; it's my dream. I hope you can make it.\n")  # Messi
print(f"Hello, how are you, {guests[5].title()}? I'm inviting you to dinner at my house, for Barca's sixth Champions League title. I hope you can make it.\n")  # Pedri
print(f"Hello, how are you, {guests[-1].title()}? I hope everything is going well, champ. I'm inviting you to dinner at my house tonight.\n")  # Dani Olmo

# Announce that only two guests can come now
print("Good afternoon, I'm truly sorry everyone, but they made my table smaller and only two people will be able to make it. I'm really sorry and I hope you all have a great day.\n")

# Remove guests one by one with pop() until only two remain
popped_guest = guests.pop()  # Remove Dani Olmo
print(f"I'm really sorry, {popped_guest.title()}, but they cut my tables. I hope you have a good one, truly.\n")

popped_guest = guests.pop()  # Remove Pedri
print(f"I'm really sorry, {popped_guest.title()}, they made my table smaller. Maybe next time, but thank you so much for everything.\n")

popped_guest = guests.pop()  # Remove Messi
print(f"I'm truly sorry, {popped_guest.title()}, they made my table smaller. I really wanted you to come; it'll be another time. Thank you so much for everything.\n")

popped_guest = guests.pop()  # Remove Rodri
print(f"I'm really sorry, {popped_guest.title()}, they made my table smaller. Maybe next time; thank you so much for everything.\n")

popped_guest = guests.pop(0)  # Remove Lamine from the beginning of the list
print(f"I'm really sorry, {popped_guest.title()}, they made my table smaller. Maybe next time; thank you so much for everything, champ.\n")

# Let the two remaining guests know they are still invited
print(f"{guests[0].title()} is still invited, please don't miss it.\n")  # Dad
print(f"{guests[1].title()} is still invited, please don't miss it.\n")  # Mom

# Remove the last two names with del, leaving an empty list
del guests[1]  # Remove Mom
del guests[0]  # Remove Dad

# Confirm the list is empty
print(guests)

# Output:
# Hi Dad, I'm inviting you to dinner tonight. I hope you can make it.
#
# Hi Mom, I'm inviting you to dinner tonight. I hope you don't miss it.
#
# Hello, I hope everything is going well, Messi. I'm inviting you to dinner; it's my dream. I hope you can make it.
#
# Hello, how are you, Pedri? I'm inviting you to dinner at my house, for Barca's sixth Champions League title. I hope you can make it.
#
# I found a bigger table, so I'm going to invite more people.
#
# Hello, how are you, Lamine? I'm inviting you to dinner at my house tonight, champ.
#
# Hi Dad, I'm inviting you to dinner tonight. I hope you can make it.
#
# Hi Mom, I'm inviting you to dinner tonight. I hope you don't miss it.
#
# Hello, I hope everything is going well, Rodri. I'm inviting you to dinner at my house tonight, champ.
#
# Hello, I hope everything is going well, Messi. I'm inviting you to dinner; it's my dream. I hope you can make it.
#
# Hello, how are you, Pedri? I'm inviting you to dinner at my house, for Barca's sixth Champions League title. I hope you can make it.
#
# Hello, how are you, Dani Olmo? I hope everything is going well, champ. I'm inviting you to dinner at my house tonight.
#
# Good afternoon, I'm truly sorry everyone, but they made my table smaller and only two people will be able to make it. I'm really sorry and I hope you all have a great day.
#
# I'm really sorry, Dani Olmo, but they cut my tables. I hope you have a good one, truly.
#
# I'm really sorry, Pedri, they made my table smaller. Maybe next time, but thank you so much for everything.
#
# I'm truly sorry, Messi, they made my table smaller. I really wanted you to come; it'll be another time. Thank you so much for everything.
#
# I'm really sorry, Rodri, they made my table smaller. Maybe next time; thank you so much for everything.
#
# I'm really sorry, Lamine, they made my table smaller. Maybe next time; thank you so much for everything, champ.
#
# Dad is still invited, please don't miss it.
#
# Mom is still invited, please don't miss it.
#
# []
