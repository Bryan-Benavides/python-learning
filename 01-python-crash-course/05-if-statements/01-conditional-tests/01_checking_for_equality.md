# Checking for Equality

Most conditional tests compare the current value of a variable with a specific value of interest. The simplest conditional test checks whether the value of a variable is equal to the value of interest:

```python
car = 'bmw'
print(car == 'bmw')
```

Output:

```
True
```

The first line sets the value of `car` to `'bmw'` using a single equals sign, as we have seen many times. The next line checks whether the value of `car` is `'bmw'` using a double equals sign (`==`). The equality operator returns `True` if the values on the right and left of the operator match, and `False` if they do not. The values in this example match, so Python returns `True`.

When the value of `car` is a different name, the test returns `False`:

```python
car = 'audi'
print(car == 'bmw')
```

Output:

```
False
```

A single equals sign is actually a statement; we could read the first line of code as "Set the value of `car` equal to `'audi'`". A double equals sign asks the question: "Is the value of `car` equal to `'bmw'`?" Most programming languages use equals signs this way.
