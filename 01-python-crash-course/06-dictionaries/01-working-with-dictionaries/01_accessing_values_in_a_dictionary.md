# Accessing Values in a Dictionary

To get the value associated with a key, give the name of the dictionary and place the key in square brackets, like this:

```python
alien_0 = {'color': 'green'}
print(alien_0['color'])
```

This returns the value associated with the key `'color'` in the dictionary `alien_0`:

```
green
```

We can have an unlimited number of key-value pairs in a dictionary. For example, this is the original `alien_0` dictionary, with two pairs:

```python
alien_0 = {'color': 'green', 'points': 5}
```

Now we can access either the color or the points of `alien_0`. If a player shoots down the green alien, we can check how many points they earn with code like this:

```python
alien_0 = {'color': 'green', 'points': 5}
new_points = alien_0['points']
print(f"You just earned {new_points} points!")
```

Once the dictionary is defined, we extract the value associated with the key `'points'` from the dictionary. That value is then assigned to the variable `new_points`. The last line prints a sentence about the points the player has just earned:

```
You just earned 5 points!
```

If we run this code every time we shoot down an alien, the points will be retrieved.
