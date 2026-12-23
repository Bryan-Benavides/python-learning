# Accessing Elements in a List

Lists are ordered collections, so you can access any of their elements by telling Python the position, or index, of the item you want. To access an element of a list, write the name of the list followed by the index of the item inside square brackets.

For example, let's get the first bicycle from the `bicycles` list:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0])
```

When you ask for one item from a list, Python returns just that item, without the square brackets:

```
trek
```

This is the clean, neatly formatted output we want users to see.

You can also use the string methods you have already learned on any item in a list. For example, you can format the item `'trek'` more neatly with the `title()` method:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0].title())
```

This example produces the same kind of output as the previous one, but now `'Trek'` starts with a capital letter.
