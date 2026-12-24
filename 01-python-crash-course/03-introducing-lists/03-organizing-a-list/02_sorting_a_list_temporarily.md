# Sorting a List Temporarily with the `sorted()` Function

To maintain the original order of a list but present it in a sorted order, we can use the `sorted()` function. The `sorted()` function lets us display the list in a particular order without affecting the actual order of the list.

Let's try this function with the list of cars.

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print("Here is the original list:")
print(cars)
print("\nHere is the sorted list:")
print(sorted(cars))
print("\nHere is the original list again:")
print(cars)
```

First, we print the list in its original order and then in alphabetical order. After displaying the list in a new order, we show that the list is still stored in its original order:

```
Here is the original list:
['bmw', 'audi', 'toyota', 'subaru']
Here is the sorted list:
['audi', 'bmw', 'subaru', 'toyota']
Here is the original list again:
['bmw', 'audi', 'toyota', 'subaru']
```

Notice that the list still exists in its original order after `sorted()` has been used. This function also accepts a `reverse=True` argument if you want to display a list in reverse alphabetical order.

Note: Sorting a list alphabetically is a little more complicated when the values are not lowercase. There are several ways to interpret capitalization when determining a sort order, and specifying the exact order can be more complex than we want to get into right now. However, most approaches to organizing a list are based directly on what we have seen in this section.
