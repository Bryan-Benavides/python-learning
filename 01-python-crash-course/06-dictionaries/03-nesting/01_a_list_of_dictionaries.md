# A List of Dictionaries

The `alien_0` dictionary contains different data about one alien, but it has no room to store information about a second alien, much less a screen full of aliens. So how can we manage a fleet of aliens? One way is to make a list of aliens in which each alien is a dictionary of information. For example, the following code creates a list of three aliens:

```python
alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}

aliens = [alien_0, alien_1, alien_2]
for alien in aliens:
    print(alien)
```

First, we create three dictionaries, each representing a different alien. We store each of these dictionaries in a list called `aliens`. Finally, we loop through the list and print each alien:

```
{'color': 'green', 'points': 5}
{'color': 'yellow', 'points': 10}
{'color': 'red', 'points': 15}
```

A more realistic example would involve more than three aliens, with code that automatically generates each alien. In the following example, we use `range()` to create a fleet of 30 aliens:

```python
# Make an empty list for storing aliens.
aliens = []

# Make 30 green aliens.
for alien_number in range(30):
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

# Show the first 5 aliens.
for alien in aliens[:5]:
    print(alien)
print("...")

# Show how many aliens have been created.
print(f"Total number of aliens: {len(aliens)}")
```

This example begins with an empty list to hold all the aliens that will be created. The `range()` function returns a series of numbers that simply tells Python how many times we want the loop to repeat. Each time the loop executes, we create a new alien and append it to the `aliens` list. We use a slice to print the first five aliens and finally print the length of the list to check that we have indeed generated the complete fleet of 30 aliens:

```
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
...
Total number of aliens: 30
```

All of these aliens have the same characteristics, but Python considers each one a separate object, which allows us to modify each alien individually.

How might we work with a group of aliens like this? Imagine that one aspect of a game makes some aliens change color and move faster as the game progresses. When it's time to change color, we can use a `for` loop and an `if` statement to make the change. For example, to change the first three aliens to yellow, with medium speed and worth 10 points each, we could do this:

```python
# Make an empty list for storing aliens.
aliens = []

# Make 30 green aliens.
for alien_number in range(30):
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

for alien in aliens[:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10

# Show the first 5 aliens.
for alien in aliens[:5]:
    print(alien)
print("...")
```

Because we want to modify the first three aliens, we loop through a slice that includes only those aliens. At this point they are all green, but that won't always be the case, so we write an `if` statement to make sure we modify only the green aliens. If the alien is green, its color changes to `'yellow'`, its speed to `'medium'`, and its value to 10 points, as we see in the following output:

```
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
...
```

We could expand this loop by adding an `elif` block that turns yellow aliens into red aliens that move quickly and are worth 15 points each. Without showing the whole program again, that loop would look like this:

```python
for alien in aliens[0:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10
    elif alien['color'] == 'yellow':
        alien['color'] = 'red'
        alien['speed'] = 'fast'
        alien['points'] = 15
```

It's common to store a number of dictionaries in a list when each dictionary contains different kinds of information about an object. For example, we can create a dictionary for each user of a website, as we did with the `user_0` dictionary in the looping topic, and store the individual dictionaries in a list called `users`. All the dictionaries in the list should have an identical structure so we can loop through the list and work with each dictionary in the same way.
