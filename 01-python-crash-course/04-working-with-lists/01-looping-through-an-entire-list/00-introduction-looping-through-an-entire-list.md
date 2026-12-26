# Looping Through an Entire List

Often we want to loop through all the entries in a list, performing the same action with each item. For example, in a game we might need to move every element on the screen by the same amount, or with a list of numbers we might need to perform the same statistical operation with each item. Perhaps we want to show all the headlines from a list of articles on a website. To perform the same action with every item in a list, you can use Python's `for` loop.

Imagine we have a list of magicians' names and want to print every name in the list. We could do this by retrieving each name individually, but this approach would lead to several problems. For one, it would be very repetitive with a long list of names. Also, we would have to change the code every time the length of the list changed. A `for` loop avoids these problems, allowing Python to manage these matters internally.

Let's use a `for` loop to print each name in a list of magicians:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(magician)
```

We start by defining a list, just as we did in Chapter 3. Next, we define a `for` loop. This line asks Python to pull a name from the magicians list and associate it with the variable `magician`. Then we tell Python to print the name that was just assigned to `magician`. After that, Python repeats lines 2 and 3 once for each name in the list. This code would read like: "For every magician in the list of magicians, print the magician's name." The output is a simple printout of each name in the list:

```
alice
david
carolina
```
