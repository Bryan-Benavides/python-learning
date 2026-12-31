# Looping Through a Dictionary's Keys in a Particular Order

Looping through a dictionary returns the items in the same order in which they were inserted. But sometimes we are interested in having the loop follow a different order.

One way to do this is to sort the keys as they are returned in the `for` loop. We can use the `sorted()` function to get a copy of the keys in order:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll.")
```

This `for` statement is like others of the same kind, except that we have wrapped `dictionary.keys()` in a `sorted()` function. This tells Python to make a list of all the keys in the dictionary and sort it before starting the loop. The output shows everyone who took the poll, with the names in order:

```
Edward, thank you for taking the poll.
Jen, thank you for taking the poll.
Phil, thank you for taking the poll.
Sarah, thank you for taking the poll.
```
