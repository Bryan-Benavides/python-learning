# Example 1: Loop through all the values in a dictionary
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
print("The following languages have been mentioned:")
for language in favorite_languages.values():
    print(language.title())
# Output:
# The following languages have been mentioned:
# Python
# C
# Rust
# Python

# Example 2: Use set() to avoid repetitions
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
print("The following languages have been mentioned:")
for language in set(favorite_languages.values()):
    print(language.title())
# Output (the order of a set can vary between runs):
# The following languages have been mentioned:
# Python
# C
# Rust
