# Extra Exercise: Sets of Languages
# Create a dictionary that stores the favorite programming languages of
# several people. Some people should share the same language.
# - Use set() to get only the unique languages.
# - Use a for loop with sorted() to print each unique language in
#   alphabetical order.
# - Use len() to print how many unique languages are in the set.

# Store each person's favorite programming language in a dictionary.
favorite_languages = {
    'wilberth': 'java',
    'efren': 'c#',
    'pablo': 'rust',
    'john': 'c',
    'eric': 'python',
    'deric': 'c',
    'alex': 'java',
}

# Print the unique languages in alphabetical order.
print("List of languages in alphabetical order:")

# Use set() to keep only the unique languages.
unique_languages = set(favorite_languages.values())

for language in sorted(unique_languages):
    print(language.title())

# Print the number of unique languages in the poll.
print(
    f"\nThe number of unique languages in the poll is: "
    f"{len(unique_languages)}"
)

# Output:
# List of languages in alphabetical order:
# C
# C#
# Java
# Python
# Rust
#
# The number of unique languages in the poll is: 5
