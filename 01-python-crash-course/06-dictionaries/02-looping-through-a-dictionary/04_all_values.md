# Looping Through All the Values in a Dictionary

If you are mainly interested in the values contained in a dictionary, you can use the `values()` method to get a list of values without keys. For example, if we only wanted a list of all the languages chosen in our programming poll without the name of the person who chose each one, we would do this:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
print("The following languages have been mentioned:")
for language in favorite_languages.values():
    print(language.title())
```

The `for` statement pulls each value from the dictionary and assigns it to the variable `language`. When these values are printed, we get a list of all the languages chosen:

```
The following languages have been mentioned:
Python
C
Rust
Python
```

This approach pulls all the values from the dictionary without checking for repetitions. This can work with a small number of values, but in a poll with many respondents, it would result in a very repetitive list. To see each language chosen without repetitions, we can use a set. A "set" is a collection in which each item must be unique:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
print("The following languages have been mentioned:")
for language in set(favorite_languages.values()):
    print(language.title())
```

When we put a collection of values with duplicate items into `set()`, Python identifies the unique items in the collection and creates a set with them. Here we use `set()` to extract the unique languages in `favorite_languages.values()`.

The result is a list without repetitions of the languages the respondents have mentioned:

```
The following languages have been mentioned:
Python
C
Rust
```

As you learn to work with Python, you will discover built-in features of the language that will help you do exactly what you want with your data.

> **Note:** You can create a set directly using braces and separating the elements with commas:

```python
>>> languages = {'python', 'rust', 'python', 'c'}
>>> languages
{'rust', 'python', 'c'}
```

It is easy to confuse sets and dictionaries because both use braces. When you see braces but no key-value pairs, it is most likely a set. Unlike lists and dictionaries, sets do not keep their items in a specific order.
