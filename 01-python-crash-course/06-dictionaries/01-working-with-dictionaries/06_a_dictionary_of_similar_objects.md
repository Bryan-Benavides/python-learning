# A Dictionary of Similar Objects

The previous example involved storing different kinds of information about one object: an alien in a game. We can also use a dictionary to store one kind of information about several objects. For example, we could poll a number of people and ask them for their favorite programming language. A dictionary is useful for storing the results of a simple poll like this:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
```

As you can see, we have broken a larger dictionary into several lines. Each key is the name of a person who responded to the poll, and each value is the language chosen by that person. When you need more than one line to define a dictionary, press Enter after the opening brace. Then indent the line one level (four spaces) and write the first key-value pair, followed by a comma. From then on, each time you press Enter, your text editor should indent all key-value pairs so they align with the first one.

When you have finished defining the dictionary, add a closing brace on a new line after the last key-value pair and indent it one level so it aligns with the keys. It is helpful to include a comma after the last pair as well; then it will be ready for another pair to be added on the next line if needed.

> **Note:** Most text editors include some functionality to help format large lists and dictionaries, like the one in this example. There are other ways to format long dictionaries, so you may see slightly different formats in your editor or in other sources.

To use this dictionary, given the name of a person who took the poll, we can look up their favorite language quickly:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
language = favorite_languages['sarah'].title()
print(f"Sarah's favorite language is {language}.")
```

To see which language Sarah chose, we request the value like this:

```python
favorite_languages['sarah']
```

We use this syntax to pull Sarah's favorite language from the dictionary and assign it to the variable `language`. Creating a new variable makes for a much cleaner `print()` call. The output shows Sarah's favorite language:

```
Sarah's favorite language is C.
```

We could use the same syntax with any subject represented in the dictionary.
