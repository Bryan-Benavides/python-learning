# Exercise 6-3: Glossary
# You can use a Python dictionary to model a real dictionary. However, to
# avoid confusion, we will call it a "glossary".
# - Think of five programming words you have learned in previous chapters
#   and use them as keys in your glossary. Store their meanings as values.
# - Print each word and its meaning in a cleanly formatted output. You could
#   print the word followed by a colon and then the definition, or the word
#   on one line and the indented definition on a second line. Use the
#   newline character (\n) to insert a blank line between each
#   word-definition pair in the output.

# Define a glossary with five programming terms and their meanings.
glossary = {
    'variable': 'It is a space in memory that allows us to store types of '
                'values; it is like a label to which we can assign values. '
                'A variable refers to a value.',
    'list': 'A list is a collection of elements ordered in a particular way.',
    'tuple': 'A tuple is an immutable list, that is, it is a collection of '
             'immutable elements; this makes it a simple data structure '
             'compared to a list.',
    'conditional test': 'It is an expression that can evaluate to true '
                        '(True) or false (False).',
    'dictionary': 'It is a collection of key-value pairs, in which each value '
                  'is associated/connected to a key, allowing us to access '
                  'values through keys.',
}

print("Meanings of some programming concepts")

print("\nVariable:")
print(glossary['variable'])

print("\nList:")
print(glossary['list'])

print("\nTuple:")
print(glossary['tuple'])

print("\nConditional test:")
print(glossary['conditional test'])

print("\nDictionary:")
print(glossary['dictionary'])

# Output:
# Meanings of some programming concepts
#
# Variable:
# It is a space in memory that allows us to store types of values; it is like a label to which we can assign values. A variable refers to a value.
#
# List:
# A list is a collection of elements ordered in a particular way.
#
# Tuple:
# A tuple is an immutable list, that is, it is a collection of immutable elements; this makes it a simple data structure compared to a list.
#
# Conditional test:
# It is an expression that can evaluate to true (True) or false (False).
#
# Dictionary:
# It is a collection of key-value pairs, in which each value is associated/connected to a key, allowing us to access values through keys.
