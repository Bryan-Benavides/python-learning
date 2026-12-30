# Removing Key-Value Pairs

When you no longer need a piece of information stored in a dictionary, you can use the `del` statement to completely remove a key-value pair. All you need is the name of the dictionary and the key you want to delete.

For example, let's remove the key `'points'` from the dictionary `alien_0` along with its value:

```python
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)
del alien_0['points']
print(alien_0)
```

The `del` statement tells Python to delete the key `'points'` from the dictionary `alien_0` and to remove the value associated with that key as well. The output shows that the key `'points'` and its value, 5, have been removed, but the rest of the dictionary is unaffected:

```
{'color': 'green', 'points': 5}
{'color': 'green'}
```

> **Note:** Keep in mind that the deleted key-value pair is removed permanently.
