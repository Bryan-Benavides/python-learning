# Defining a Tuple

A tuple is very similar to a list, except that it uses parentheses instead of square brackets. Once you define a tuple, you can access individual elements using their indexes, just as you would with a list. For example, if we have a rectangle that should always be the same size, we can make sure it does not change by storing its dimensions in a tuple:

```python
dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])
```

We define the tuple `dimensions` using parentheses instead of square brackets. Then we print each element of the tuple individually using the same syntax we have been using to access elements of a list:

```
200
50
```

Let's see what happens if we try to change one of the elements of the tuple `dimensions`:

```python
dimensions = (200, 50)
dimensions[0] = 250
```

This code tries to change the value of the first dimension, but Python returns a type error. Basically, because we are trying to alter a tuple, which cannot be done with this type of object, Python tells us that we cannot assign a new value to an element of a tuple:

```
Traceback (most recent call last):
  File "dimensions.py", line 2, in <module>
    dimensions[0] = 250
TypeError: 'tuple' object does not support item assignment
```

This is good because we want Python to raise an error when a line of code tries to change the dimensions of the rectangle.

> **Note:** Tuples are technically defined by the presence of a comma; the parentheses make them look clearer and more readable. If you want to define a tuple with only one element, you need to include a comma:

```python
my_t = (3,)
```

It does not usually make much sense to create a tuple with only one element, but it can happen when tuples are generated automatically.
