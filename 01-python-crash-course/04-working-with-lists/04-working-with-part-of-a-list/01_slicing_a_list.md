# Slicing a List

To slice a list, you specify the indexes of the first and last elements you want to work with. As with the `range()` function, Python stops one element before the second index you specify. To get the first three elements of a list, you would request indexes 0 through 3, which would give you elements 0, 1, and 2.

The following example shows a list of players on a team:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:3])
```

This code prints a slice of the list. The output keeps the list structure and includes the first three players:

```
['charles', 'martina', 'michael']
```

You can generate any subset of a list. For example, if you want the second, third, and fourth elements of a list, you would start the slice at index 1 and end it at index 4:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[1:4])
```

This time, the slice starts with `'martina'` and ends with `'florence'`:

```
['martina', 'michael', 'florence']
```

If you omit the first index in a slice, Python automatically starts at the beginning of the list:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[:4])
```

Without a starting index, Python starts at the beginning:

```
['charles', 'martina', 'michael', 'florence']
```

If we want the slice to include the end of the list, we can use a similar syntax. For example, if we want all the elements from the third one to the last one, we would start at index 2 and omit the second index:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[2:])
```

Python returns all the elements from the third one to the end of the list:

```
['michael', 'florence', 'eli']
```

This syntax lets you get all the elements from any point in the list to the end, no matter how long the list is. Remember that a negative index returns an element a certain distance from the end of the list; therefore, we can get any slice from the end of a list. For example, if we want the last three players in the list, we can use the slice `players[-3:]`:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[-3:])
```

This prints the names of the last three players and would keep working even if the list changed size.

> **Note:** You can include a third value between the brackets that indicate a slice. If you do, you are telling Python how many elements to skip in the specified range. For example, `players[0:5:2]` returns every other player from the beginning to the end of the list:

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:5:2])
```

```
['charles', 'michael', 'eli']
```
