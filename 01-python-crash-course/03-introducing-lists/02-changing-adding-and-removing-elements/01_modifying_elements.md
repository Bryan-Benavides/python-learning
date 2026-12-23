# Modifying Elements in a List

The syntax for changing an element is similar to the syntax for accessing one. To change an item, write the name of the list followed by the index of the element you want to modify, and then give the new value you want to assign.

For example, suppose we have a list of motorcycles whose first item is `'honda'`. How do we change that first item after the list has been created?

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
motorcycles[0] = 'ducati'
print(motorcycles)
```

In this example we define the list `motorcycles`, with `'honda'` as its first item. Then we change the value of the first element to `'ducati'`. The output shows that the first item has really changed, while the rest of the list stays the same:

```
['honda', 'yamaha', 'suzuki']
['ducati', 'yamaha', 'suzuki']
```

You can change the value of any element in a list, not just the first one.
