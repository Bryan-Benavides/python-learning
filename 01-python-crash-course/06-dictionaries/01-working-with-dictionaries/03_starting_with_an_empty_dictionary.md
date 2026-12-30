# Starting with an Empty Dictionary

Sometimes it is convenient, or even necessary, to start with an empty dictionary and then add items to it. To start filling an empty dictionary, define one with empty braces and then add each key-value pair on its own line. For example, here is how we would create the dictionary `alien_0` using this technique:

```python
alien_0 = {}
alien_0['color'] = 'green'
alien_0['points'] = 5
print(alien_0)
```

First we define an empty `alien_0` dictionary; then we add the color and point values to it. The result is the dictionary we have used in earlier examples:

```
{'color': 'green', 'points': 5}
```

As a general rule, we use empty dictionaries when we are storing data provided by a user or when we write code that generates many key-value pairs automatically.
