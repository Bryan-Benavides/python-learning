# Indenting Unnecessarily After the Loop

If you accidentally indent code that should run after a loop has finished, that code is repeated once for each item in the list. Sometimes this makes Python report an error, but it is often a logical error.

For example, let's see what happens if we accidentally indent the line that thanked the group of magicians for the show as a whole:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")
    print("Thank you everyone, that was a great magic show!")
```

Because the last line is indented, it prints once for each person in the list:

```
Alice, that was a great trick!
I can't wait to see your next trick, Alice.

Thank you everyone, that was a great magic show!
David, that was a great trick!
I can't wait to see your next trick, David.

Thank you everyone, that was a great magic show!
Carolina, that was a great trick!
I can't wait to see your next trick, Carolina.

Thank you everyone, that was a great magic show!
```

This is another logical error, similar to the one in "Forgetting to Indent Additional Lines." Because Python does not know what we intend the code to do, it runs everything that is written in valid syntax. If an action repeats several times when it should run only once, you probably need to remove the indentation from that action.
