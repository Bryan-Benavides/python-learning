# Modifying Values in a Dictionary

To modify a value in a dictionary, give the name of the dictionary with the key in square brackets and the new value you want associated with that key. For example, if we wanted to change the color of the alien from green to yellow as the game progresses, we would do this:

```python
alien_0 = {'color': 'green'}
print(f"The alien is {alien_0['color']}.")
alien_0['color'] = 'yellow'
print(f"The alien is now {alien_0['color']}.")
```

First, we define a dictionary for `alien_0` that contains only the color, and then we change the value associated with the key `'color'` to `'yellow'`. The output shows that the alien has changed from green to yellow:

```
The alien is green.
The alien is now yellow.
```

To see a more interesting example, let's track the position of an alien that can move at different speeds. We will store a value representing its current speed and then use it to determine how far the alien should move to the right:

```python
alien_0 = {'x_position': 0, 'y_position': 25, 'speed': 'medium'}
print(f"Original position: {alien_0['x_position']}")
# Move the alien to the right.
# Determine how far to move the alien based on its current speed.
if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    # This must be a fast alien.
    x_increment = 3
# The new position is the old position plus the increment.
alien_0['x_position'] = alien_0['x_position'] + x_increment
print(f"New position: {alien_0['x_position']}")
```

We start by defining an alien with an initial x-position, a y-position, and a speed of `'medium'`. We have omitted the color and point values to simplify things, but this example would work the same if we had included those pairs. We also print the value of `x_position` to see how far the alien moves to the right.

An `if-elif-else` chain determines how far the alien should move to the right and assigns this value to the variable `x_increment`. If the alien's speed is `'slow'`, it moves one unit to the right; if it is `'medium'`, it moves two units to the right; and if it is `'fast'`, it moves three units. Once the increment has been calculated, it is added to the value of `x_position` and the result is stored in the `x_position` key of the dictionary.

Because this is a medium-speed alien, its position shifts two units to the right:

```
Original position: 0
New position: 2
```

This technique is great: by changing one value in the alien's dictionary, we can change the overall behavior of the alien. For example, to turn this medium-speed alien into a fast alien, we would add this line:

```python
alien_0['speed'] = 'fast'
```

The `if-elif-else` block will assign a higher value to `x_increment` the next time the code runs.
