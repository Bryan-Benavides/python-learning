# Example 1: Store a list in a dictionary
# Store information about a pizza being ordered.
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
}

# Summarize the order.
print(f"You ordered a {pizza['crust']}-crust pizza "
    "with the following toppings:")

for topping in pizza['toppings']:
    print(f"\t" + topping)
# Output:
# You ordered a thick-crust pizza with the following toppings:
#     mushrooms
#     extra cheese

# Example 2: Loop through a dictionary whose values are lists
favorite_languages = {
    'jen': ['python', 'rust'],
    'sarah': ['c'],
    'edward': ['rust', 'go'],
    'phil': ['python', 'haskell'],
}

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")
# Output:
#
# Jen's favorite languages are:
#     Python
#     Rust
#
# Sarah's favorite languages are:
#     C
#
# Edward's favorite languages are:
#     Rust
#     Go
#
# Phil's favorite languages are:
#     Python
#     Haskell

# Example 3: Adjust singular/plural wording based on the number of languages
favorite_languages = {
    'jen': ['python', 'rust'],
    'sarah': ['c'],
    'edward': ['rust', 'go'],
    'phil': ['python', 'haskell'],
}

for name, languages in favorite_languages.items():
    if len(languages) > 1:
        print(f"\n{name.title()}'s favorite languages are:")
    else:
        print(f"\n{name.title()}'s favorite language is:")
    for language in languages:
        print(f"\t{language.title()}")
# Output:
#
# Jen's favorite languages are:
#     Python
#     Rust
#
# Sarah's favorite language is:
#     C
#
# Edward's favorite languages are:
#     Rust
#     Go
#
# Phil's favorite languages are:
#     Python
#     Haskell
