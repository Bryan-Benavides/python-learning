# Exercise 6-6: Polling
# Use the favorite_languages example from 01-working-with-dictionaries
# (06_a_dictionary_of_similar_objects.py), also used in this topic's
# examples.
# - Make a list of people who should take the favorite languages poll.
#   Include some names that are already in the dictionary and some that are
#   not.
# - Loop through the list of people who should take the poll. If they have
#   already taken it, thank them for responding. If they have not yet taken
#   it, print a message inviting them to take the poll.

# Define a dictionary with the names of the people surveyed (keys) and their
# favorite languages (values).
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

# Define a list with the names of people who have and have not been surveyed.
people = ['wilberth', 'bryan', 'edward', 'pablo', 'jen']

# Loop through the list and print a message depending on whether each person
# has already responded.
for person in people:
    if person in favorite_languages:
        print("Thank you for taking the poll!")
    else:
        print("I invite you to take the poll, it's great!")

# Output:
# I invite you to take the poll, it's great!
# I invite you to take the poll, it's great!
# Thank you for taking the poll!
# I invite you to take the poll, it's great!
# Thank you for taking the poll!
