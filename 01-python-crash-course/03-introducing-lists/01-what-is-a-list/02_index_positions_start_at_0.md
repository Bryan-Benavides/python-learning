# Index Positions Start at 0, Not 1

Python considers the first item in a list to be at position 0, not position 1. This happens in most programming languages, and the reason has to do with how list operations are implemented at a lower level. If you get unexpected results, ask yourself whether you are making a simple (but common) off-by-one mistake.

The second item in a list has index 1. Using this counting system, you can get any item you want by subtracting one from its position in the list. For example, to access the fourth item, you need to ask for index 3.

The following code requests the bicycles at indexes 1 and 3:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[1])
print(bicycles[3])
```

This code returns the second and fourth bicycles in the list:

```
cannondale
specialized
```

Python has a special syntax for accessing the last item in a list. If you ask for the item with index -1, Python always returns the last item in the list:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[-1])
```

This code returns the value `'specialized'`. This syntax is useful because you often want to access the last items of a list without knowing its exact length.

This convention extends to other negative index values. Index -2 returns the second-to-last item in the list, -3 returns the third item from the end, and so on.
