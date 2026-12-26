# A Closer Look at Looping

The concept of a loop is important, because it is one of the most common ways a computer automates repetitive tasks. For example, in a simple loop like the one we used with `magicians`, Python initially reads the first line of the loop:

```python
for magician in magicians:
```

This line tells Python to retrieve the first value from the `magicians` list and associate it with the variable `magician`. This first value is `'alice'`. Next, Python reads the next line:

```python
    print(magician)
```

Python prints the current value of `magician`, which is still `'alice'`. Because the list contains more values, Python returns to the first line of the code:

```python
for magician in magicians:
```

Python retrieves the next name from the list, `'david'`, and associates that value with the variable `magician`. Then it executes the line:

```python
    print(magician)
```

Python prints the current value of `magician`, which is now `'david'`. It then repeats the entire loop one more time with the last value in the list, `'carolina'`. Since there are no more values, Python moves on to the next line of the program. In this case, there is nothing after the `for` loop, so the program ends.

When you use loops for the first time, keep in mind that the set of steps is repeated once for each item in the list, regardless of how many items there are. If your list has a million items, Python repeats these steps a million times, usually very quickly.

Also keep in mind when writing your own `for` loops that you can choose any name you want for the temporary variable that will be associated with each value in the list. However, it is a good idea to use a meaningful name that represents a single item in the list. For example, these would be good ways to start a `for` loop for a list of cats, a list of dogs, and a general list: `for cat in cats:`, `for dog in dogs:`, and `for item in list_of_items:`.

These naming conventions can help you follow the action being performed with each item inside a `for` loop. Using singular and plural names can help you identify whether a section of code works with a single item from a list or with the entire list.
