# Looping Through a Slice

We can use a slice with a `for` loop if we want to loop through a subset of elements in a list. In the following example, we loop through the first three players and print their names as part of a simple roster:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())
```

Instead of looping through the entire list of players, Python loops through only the first three names:

```
Here are the first three players on my team:
Charles
Martina
Michael
```

Slices are useful in many situations. For example, when creating a game, we can add a player's final score to a list each time the player finishes playing. We could then get the player's three highest scores by sorting the list in decreasing order and taking a slice that includes only the first three results. When working with data, slices can be used to process data in sections of a specific size. And if we are creating a web application, we can use slices to display information on a series of pages with an appropriate amount of information on each page.
