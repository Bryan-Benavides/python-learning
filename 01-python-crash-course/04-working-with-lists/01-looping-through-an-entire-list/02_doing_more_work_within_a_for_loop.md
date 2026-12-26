# Doing More Work Within a `for` Loop

We can do almost anything with each item in a `for` loop. Continuing with the previous example, let's print a message for each magician, telling them they performed a great trick:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
```

The only difference in this code is where we compose a message for each magician, starting with their name. On the first pass through the loop, the magician's name is `'alice'`, so Python starts the first message with the name `'Alice'`. On the second pass, the message starts with `'David'`, and on the third, with `'Carolina'`.

The output shows a personalized message for each magician in the list:

```
Alice, that was a great trick!
David, that was a great trick!
Carolina, that was a great trick!
```

We can write as many lines of code as we want in the `for` loop. All indented lines under the `for magician in magicians` line are considered inside the loop, and each one runs once for each value in the list. So we can work with each value in the list as much as we want.

Let's add a second line to our message, telling each magician that we are looking forward to seeing their next trick:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")
```

Because we indented both `print()` calls, each line runs once for each magician in the list. The newline (`\n`) in the second `print()` call inserts a blank line after each pass through the loop. This creates clearly grouped messages for each person in the list:

```
Alice, that was a great trick!
I can't wait to see your next trick, Alice.

David, that was a great trick!
I can't wait to see your next trick, David.

Carolina, that was a great trick!
I can't wait to see your next trick, Carolina.
```

We can use as many lines as we want in our `for` loops. In practice, you will often find it useful to perform several different operations with each item in a list using one of these loops.
