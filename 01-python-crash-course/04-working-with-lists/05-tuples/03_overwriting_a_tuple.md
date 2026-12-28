# Overwriting a Tuple

Although you cannot modify a tuple, you can assign a new value to a variable that represents a tuple. For example, if we wanted to change the dimensions of this rectangle, we could redefine the entire tuple:

```python
dimensions = (200, 50)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)
```

The first four lines define the original tuple and print the initial dimensions. Then we associate the new tuple with the variable `dimensions` and print the new dimensions. Python does not raise an error this time because reassigning a variable is valid:

```
Original dimensions:
200
50

Modified dimensions:
400
100
```

Compared with lists, tuples are simple data structures. Use them when you want to store a set of values that should not change throughout the life of a program.
