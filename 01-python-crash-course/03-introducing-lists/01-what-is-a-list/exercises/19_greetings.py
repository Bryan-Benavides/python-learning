# Exercise 3-2: Greetings
# Start with the list you used in Exercise 3-1, but instead of just printing
# each person's name, print a message to them. The text of each message
# should be the same, but each message should be personalized with the
# person's name.

# Friend list (lowercase names so .title() formats them nicely)
friends = ['wilberth', 'pablo', 'mick', 'gerald', 'mauricio', 'ricardo']

# Print a personalized message for each friend
print(f"{friends[0].title()}, you are the one and only best Sensei.")  # Wilberth
print(f"{friends[1].title()}, you are my most authentic friend, forever.")  # Pablo
print(f"{friends[2].title()}, my friend through every experience.")  # Mick
print(f"{friends[3].title()}, such an adventurous person.")  # Gerald
print(f"{friends[4].title()}, a very funny friend and a great person.")  # Mauricio
print(f"{friends[5].title()}, a very strange person, but a good one.")  # Ricardo

# Output:
# Wilberth, you are the one and only best Sensei.
# Pablo, you are my most authentic friend, forever.
# Mick, my friend through every experience.
# Gerald, such an adventurous person.
# Mauricio, a very funny friend and a great person.
# Ricardo, a very strange person, but a good one.
