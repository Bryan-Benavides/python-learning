# Sorting a List Permanently with the `sort()` Method

The `sort()` method in Python makes it relatively easy to sort a list. Imagine you have a list of cars and want to store them in alphabetical order. To simplify the task, we will assume that all the values in the list are lowercase.

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)
```

The `sort()` method changes the order of the list permanently. The cars are now in alphabetical order, and you can never return to the original order:

```
['audi', 'bmw', 'subaru', 'toyota']
```

You can also sort this list in reverse alphabetical order by passing the `reverse=True` argument to the `sort()` method. The following example sorts the list of cars in reverse alphabetical order:

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort(reverse=True)
print(cars)
```

Again, the change to the list's order is permanent:

```
['toyota', 'subaru', 'bmw', 'audi']
```
