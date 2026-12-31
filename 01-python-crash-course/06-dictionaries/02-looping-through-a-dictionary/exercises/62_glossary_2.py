# Exercise 6-4: Glossary 2
# Now that you know how to loop through a dictionary, clean up the code from
# Exercise 6-3 by replacing the print() calls with a loop that goes through
# the keys and values of the dictionary. When you are sure your loop works,
# add five more Python-related terms to your glossary. When you run the
# program again, these new words and definitions should automatically be
# included in the output.

# Define a glossary with programming terms and their meanings.
glossary = {
    'string': 'A string is a series of characters.',
    'variable': 'It is a space in memory that allows us to store types of '
                'values; it is like a label to which we can assign values. '
                'A variable refers to a value.',
    'constant': 'A constant is an immutable value; it is like a variable '
                'that has a fixed, unchangeable value.',
    'statement': 'A statement is a complete instruction that is executed to '
                 'perform an action, such as the simple del statement and '
                 'the compound if statement.',
    'list': 'A list is a collection of elements ordered in a particular way.',
    'tuple': 'A tuple is an immutable list, that is, it is a collection of '
             'immutable elements; this makes it a simple data structure '
             'compared to a list.',
    'conditional test': 'It is an expression that can evaluate to true '
                        '(True) or false (False).',
    'dictionary': 'It is a collection of key-value pairs, in which each value '
                  'is associated/connected to a key, allowing us to access '
                  'values through keys.',
    'loop': 'A loop in programming is a structure that allows a block of '
            'code to be repeated several times, while a condition is met or '
            'when going through a sequence of elements, to automate tasks '
            'and solve problems more efficiently.',
    'float': 'A float is a number with a decimal point.',
}

# Loop through the glossary and print each word with its meaning.
for word, definition in glossary.items():
    print(f"\n{word.title()}:")
    print(f"{definition}")

# Output:
#
# String:
# A string is a series of characters.
#
# Variable:
# It is a space in memory that allows us to store types of values; it is like a label to which we can assign values. A variable refers to a value.
#
# Constant:
# A constant is an immutable value; it is like a variable that has a fixed, unchangeable value.
#
# Statement:
# A statement is a complete instruction that is executed to perform an action, such as the simple del statement and the compound if statement.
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
#
# Loop:
# A loop in programming is a structure that allows a block of code to be repeated several times, while a condition is met or when going through a sequence of elements, to automate tasks and solve problems more efficiently.
#
# Float:
# A float is a number with a decimal point.
