# Using get() to Access Values

Using keys in square brackets to retrieve the value you are interested in from a dictionary can cause a problem: if the key you ask for does not exist, you will get an error.

Let's see what happens when we ask for the point value of an alien that does not have that piece of data set:

```python
alien_0 = {'color': 'green', 'speed': 'slow'}
print(alien_0['points'])
```

The result is a traceback that shows a `KeyError`:

```
Traceback (most recent call last):
  File "alien_no_points.py", line 2, in <module>
    print(alien_0['points'])
          ~~~~~~~^^^^^^^^^^
KeyError: 'points'
```

We will see more about how to handle errors like this in general later in the guide. For dictionaries specifically, we can use the `get()` method to set a default value that will be returned if the requested key does not exist.

The `get()` method requires a key as its first argument. As an optional second argument, we can pass the value to return if the key does not exist:

```python
alien_0 = {'color': 'green', 'speed': 'slow'}
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
```

If the key `'points'` exists in the dictionary, we get the corresponding value. If it does not exist, we get the default value. In this case, `points` does not exist, so we get a message telling us that no point value is assigned instead of an error:

```
No point value assigned.
```

If there is a chance that the key you are looking for does not exist, consider using the `get()` method instead of square-bracket notation.

> **Note:** If we leave out the second argument in a call to `get()` and the key does not exist, Python will return the value `None`. The special value `None` means "no value exists." It is not an error; it is a special value that indicates the absence of a value. We will see more uses of `None` later in the guide.
