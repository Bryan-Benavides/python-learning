# Adding New Key-Value Pairs

Dictionaries are dynamic structures. We can add new key-value pairs to a dictionary at any time. To add a new pair, give the name of the dictionary followed by the new key in square brackets along with the new value.

Let's add two pieces of information to the dictionary `alien_0`: the alien's x and y coordinates, which will help us display it in a specific position on the screen. We will place the alien at the left edge of the screen, 25 pixels from the top. Because screen coordinates usually start at the top-left corner, we will place the alien at the left edge by setting the x-coordinate to 0 and 25 pixels from the top edge by setting the y-coordinate to 25, like this:

```python
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)
alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)
```

We start by defining the same dictionary we have been working with and then print it to see its information. Next, we add a new key-value pair to the dictionary: the key `'x_position'` with the value 0. We do the same with the key `'y_position'`. When we print the modified dictionary, we see the two new pairs:

```
{'color': 'green', 'points': 5}
{'color': 'green', 'points': 5, 'x_position': 0, 'y_position': 25}
```

The final version of the dictionary contains four key-value pairs. The two original pairs specify the alien's color and point value. The other two specify its position.

Dictionaries retain the order in which they are defined. When you print a dictionary or loop through its items, you will find them in the same order in which you added them to the dictionary.
