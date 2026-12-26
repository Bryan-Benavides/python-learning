# Doing Something After a `for` Loop

What happens once a `for` loop finishes running? Usually, we will want to summarize a block of output or move on to the next task the program needs to complete.

Any lines of code after a `for` loop that are not indented run only once, without repetition. Let's write a message thanking the group of magicians as a whole for a great show. To show this group message after all the individual messages we have printed, we place the thank-you message after the `for` loop, without indentation:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")
print("Thank you, everyone. That was a great magic show!")
```

The first two `print()` calls repeat once for each magician in the list. However, because the last line is not indented, it prints only once:

```
Alice, that was a great trick!
I can't wait to see your next trick, Alice.

David, that was a great trick!
I can't wait to see your next trick, David.

Carolina, that was a great trick!
I can't wait to see your next trick, Carolina.

Thank you, everyone. That was a great magic show!
```

When you process data with a `for` loop, you will notice that this is a good way to summarize an operation performed on an entire set of data. For example, you could use a `for` loop to initialize a game by looping through a list of characters and displaying each one on the screen. Then you could write additional code after the loop so that a button to start playing appears once all the characters are drawn on the screen.
