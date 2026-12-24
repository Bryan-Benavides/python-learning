# Printing a List in Reverse Order

To reverse the original order of a list, you can use the `reverse()` method. If we originally stored the cars in chronological order according to when we owned them, we could easily reorganize the list in reverse chronological order:

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)
cars.reverse()
print(cars)
```

Notice that `reverse()` does not sort the list in reverse alphabetical order; it simply reverses the order of the list:

```
['bmw', 'audi', 'toyota', 'subaru']
['subaru', 'toyota', 'audi', 'bmw']
```

The `reverse()` method changes the order of a list permanently, but you can return to the original order by applying it to the same list again.
