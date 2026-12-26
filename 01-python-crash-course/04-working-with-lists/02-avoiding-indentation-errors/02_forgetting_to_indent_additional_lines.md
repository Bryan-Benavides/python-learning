# Forgetting to Indent Additional Lines

Sometimes a loop runs without errors but does not produce the expected result. This can happen when we are trying to do several tasks in a loop and forget to indent some lines. For example, this is what happens when we forget to indent the second line in the loop, which tells each magician that we are looking forward to seeing their next trick:

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
print(f"I can't wait to see your next trick, {magician.title()}.\n")
```

The second `print()` call should be indented, but because Python finds at least one indentation after the `for` statement, it does not report an error. The result is that the first `print()` call runs once for each name in the list because it is indented. The second `print()` call is not indented, so it runs only once, after the loop has finished. Since the final value is associated with the magician `'carolina'`, she is the only one who gets the message about the next trick:

```
Alice, that was a great trick!
David, that was a great trick!
Carolina, that was a great trick!
I can't wait to see your next trick, Carolina.
```

This is a logical error. The syntax is valid Python code, but the code does not produce the desired result because the logic is wrong. If you expect to see an action repeated once for each item in a list but it runs only once, check whether only one line or a group of lines needs to be indented.
