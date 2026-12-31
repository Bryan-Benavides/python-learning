# Example 1: Loop through all the keys in a dictionary
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

for name in favorite_languages.keys():
    print(name.title())
# Output:
# Jen
# Sarah
# Edward
# Phil

# Example 2: Access values inside a loop through the keys
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

friends = ['phil', 'sarah']
for name in favorite_languages.keys():
    print(f"Hi {name.title()}.")
    if name in friends:
        language = favorite_languages[name].title()
        print(f"\t{name.title()}, I see you love {language}!")
# Output:
# Hi Jen.
# Hi Sarah.
#     Sarah, I see you love C!
# Hi Edward.
# Hi Phil.
#     Phil, I see you love Python!

# Example 3: Check whether a key is in a dictionary
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")
# Output: Erin, please take our poll!
