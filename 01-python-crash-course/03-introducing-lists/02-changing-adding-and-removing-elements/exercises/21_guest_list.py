# Exercise 3-4: Guest List
# If you could invite anyone, living or deceased, to dinner, who would you
# invite? Make a list that includes at least three people you would like to
# invite to dinner. Then use your list to print a message to each person,
# inviting them to dinner.

# Guest list (lowercase names so .title() formats them nicely)
guests = ['dad', 'mom', 'messi', 'raphinha']

# Invite each person using their index and .title()
print(f"Hi {guests[0].title()}, I'm inviting you to dinner tonight. I hope you can make it.")  # Dad
print(f"Hi {guests[1].title()}, I'm inviting you to dinner tonight. I hope you don't miss it.")  # Mom
print(f"Hello, I hope everything is going well, {guests[2].title()}. I'm inviting you to dinner; it's my dream. I hope you can make it.")  # Messi
print(f"Hello, how are you, {guests[3].title()}? I'm inviting you to dinner at my house, for all your goals. I hope you can make it.")  # Raphinha

# Output:
# Hi Dad, I'm inviting you to dinner tonight. I hope you can make it.
# Hi Mom, I'm inviting you to dinner tonight. I hope you don't miss it.
# Hello, I hope everything is going well, Messi. I'm inviting you to dinner; it's my dream. I hope you can make it.
# Hello, how are you, Raphinha? I'm inviting you to dinner at my house, for all your goals. I hope you can make it.
