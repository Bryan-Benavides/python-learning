# Exercise 3-9: Dinner Guests
# Working with one of the programs from Exercises 3-4 through 3-7, use len()
# to print a message indicating the number of people you are inviting to
# dinner.

# Guest list from Exercise 3-4 (lowercase names so .title() formats them nicely)
guests = ['dad', 'mom', 'messi', 'raphinha']

# Invite each person using their index and .title()
print(f"Hi {guests[0].title()}, I'm inviting you to dinner tonight. I hope you can make it.")  # Dad
print(f"Hi {guests[1].title()}, I'm inviting you to dinner tonight. I hope you don't miss it.")  # Mom
print(f"Hello, I hope everything is going well, {guests[2].title()}. I'm inviting you to dinner; it's my dream. I hope you can make it.")  # Messi
print(f"Hello, how are you, {guests[3].title()}? I'm inviting you to dinner at my house, for all your goals. I hope you can make it.")  # Raphinha

# Print how many people are invited to dinner
print(f"The number of people I'm inviting to dinner is: {len(guests)}.")

# Output:
# Hi Dad, I'm inviting you to dinner tonight. I hope you can make it.
# Hi Mom, I'm inviting you to dinner tonight. I hope you don't miss it.
# Hello, I hope everything is going well, Messi. I'm inviting you to dinner; it's my dream. I hope you can make it.
# Hello, how are you, Raphinha? I'm inviting you to dinner at my house, for all your goals. I hope you can make it.
# The number of people I'm inviting to dinner is: 4.
