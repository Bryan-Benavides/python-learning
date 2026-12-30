# Exercise 3-5: Changing Guest List
# You just heard that one of your guests cannot make the dinner, so you
# need to send out a new set of invitations. You will have to think of
# someone else to invite.
# Start with your program from Exercise 3-4. Add a print() call at the end
# of your program stating the name of the guest who cannot make it.
# Modify your list, replacing the name of the guest who cannot make it with
# the name of the new person you are inviting.
# Print a second set of invitation messages, one for each person who is
# still in your list.

# Guest list (lowercase names so .title() formats them nicely)
guests = ['dad', 'mom', 'messi', 'raphinha']

# First set of invitations
print(f"Hi {guests[0].title()}, I'm inviting you to dinner tonight. I hope you can make it.")  # Dad
print(f"Hi {guests[1].title()}, I'm inviting you to dinner tonight. I hope you don't miss it.")  # Mom
print(f"Hello, I hope everything is going well, {guests[2].title()}. I'm inviting you to dinner; it's my dream. I hope you can make it.")  # Messi
print(f"Hello, how are you, {guests[3].title()}? I'm inviting you to dinner at my house, for all your goals. I hope you can make it.")  # Raphinha

print()

# Announce that Raphinha cannot make it
print(f"Unfortunately, {guests[3].title()} won't be able to make it to dinner. What a shame.")

# Replace Raphinha with Pedri by modifying the element at index 3
guests[3] = 'pedri'

# Second set of invitations for the updated list
print(f"Hi {guests[0].title()}, I'm inviting you to dinner tonight. I hope you can make it.")  # Dad
print(f"Hi {guests[1].title()}, I'm inviting you to dinner tonight. I hope you don't miss it.")  # Mom
print(f"Hello, I hope everything is going well, {guests[2].title()}. I'm inviting you to dinner; it's my dream. I hope you can make it.")  # Messi
print(f"Hello, how are you, {guests[3].title()}? I'm inviting you to dinner at my house, for Barca's sixth Champions League title. I hope you can make it.")  # Pedri

# Output:
# Hi Dad, I'm inviting you to dinner tonight. I hope you can make it.
# Hi Mom, I'm inviting you to dinner tonight. I hope you don't miss it.
# Hello, I hope everything is going well, Messi. I'm inviting you to dinner; it's my dream. I hope you can make it.
# Hello, how are you, Raphinha? I'm inviting you to dinner at my house, for all your goals. I hope you can make it.
#
# Unfortunately, Raphinha won't be able to make it to dinner. What a shame.
# Hi Dad, I'm inviting you to dinner tonight. I hope you can make it.
# Hi Mom, I'm inviting you to dinner tonight. I hope you don't miss it.
# Hello, I hope everything is going well, Messi. I'm inviting you to dinner; it's my dream. I hope you can make it.
# Hello, how are you, Pedri? I'm inviting you to dinner at my house, for Barca's sixth Champions League title. I hope you can make it.
