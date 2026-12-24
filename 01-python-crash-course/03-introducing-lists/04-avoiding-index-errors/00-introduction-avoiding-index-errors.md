# Avoiding Index Errors When Working with Lists

One common kind of error occurs when you work with lists for the first time. Suppose you have a list with three items and you ask for the fourth item:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles[3])
```

This example results in an index error:

```
Traceback (most recent call last):
  File "motorcycles.py", line 2, in <module>
    print(motorcycles[3])
          ~~~~~~~~~~~^^^
IndexError: list index out of range
```

Python tries to give you the item at index 3, but when it looks in the `motorcycles` list, it finds that this index does not exist. Because lists start counting at 0, this error is common. People often think the third item is number 3 because they start counting at 1. But in Python, the third item is 2 because index positions start at 0.

An index error means Python cannot find an item at the position you requested. If this happens in your program, try adjusting the index you are looking for by one. Run the program again to see if the result is correct.

Remember that when you want to access the last item in a list, you should use index -1. It always works, even if the list has changed size since you last accessed it:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles[-1])
```

Index -1 always returns the last item in a list, in this case the value `'suzuki'`:

```
suzuki
```

The only time this approach will cause an error is when you request the last item from an empty list:

```python
motorcycles = []
print(motorcycles[-1])
```

Because there are no items in `motorcycles`, Python returns another index error:

```
Traceback (most recent call last):
  File "motorcycles.py", line 3, in <module>
    print(motorcycles[-1])
          ~~~~~~~~~~~^^^^
IndexError: list index out of range
```

Note: If an index error occurs and you do not know how to fix it, try printing the list or printing its length. Your list may be very different from what you imagined, especially if you have managed it dynamically in your program. Seeing the actual list or the exact number of items it contains can help you resolve these kinds of logic errors.
