# Exercise 6-4: Glossary 2
# Now that you know how to loop through a dictionary, clean up the code from
# Exercise 6-3 by replacing the print() calls with a loop that goes through
# the keys and values of the dictionary. When you are sure your loop works,
# add five more Python-related terms to your glossary. When you run the
# program again, these new words and definitions should automatically be
# included in the output.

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

# Loop through the glossary and print each word with its meaning.
for word, definition in glossary.items():
    print(f"\n{word.title()}:")
    print(f"{definition}")

# Output:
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
# Conditional Test:
# It is an expression that can evaluate to true (True) or false (False).
#
# Dictionary:
# It is a collection of key-value pairs, in which each value is associated/connected to a key, allowing us to access values through keys.
