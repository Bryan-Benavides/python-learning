# Exercise 3-6: More Guests
# You just found a bigger dinner table, so now more space is available.
# Think of three more guests to invite to dinner.
# Start with your program from Exercise 3-4 or 3-5. Add a print() call to
# the end of your program informing people that you found a bigger dinner
# table.
# Use insert() to add one new guest to the beginning of your list.
# Use insert() to add one new guest to the middle of your list.
# Use append() to add one new guest to the end of your list.
# Print a new set of invitation messages, one for each person in your list.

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
print(f"Hello, how are you, {guests[-1].title()}? I hope everything is going well, champ. I'm inviting you to dinner at my house tonight.")  # Dani Olmo (last item)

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
