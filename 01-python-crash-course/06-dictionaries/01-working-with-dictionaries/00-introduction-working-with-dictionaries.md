# Working with Dictionaries

A Python dictionary is a collection of key-value pairs. Each key is connected to a value, and we can use a key to access the value associated with it. A key's value can be a number, a string, a list, or even another dictionary. In fact, we can use any object that we create in Python as a value in a dictionary.

In Python, a dictionary is wrapped in braces (`{}`), with a series of key-value pairs inside the braces, as we saw in the previous example:

```python
alien_0 = {'color': 'green', 'points': 5}
```

A key-value pair is a set of values associated with each other. When we provide a key, Python returns the value associated with it. Each key is connected to its value by a colon, and individual key-value pairs are separated by commas. We can store as many key-value pairs as we want in a dictionary.

The simplest dictionary has exactly one key-value pair, as we see in this modified version of `alien_0`:

```python
alien_0 = {'color': 'green'}
```

This dictionary stores one piece of information about `alien_0`: its color. The string `'color'` is the key, and its associated value is `'green'`.
