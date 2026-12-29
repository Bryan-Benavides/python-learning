# Ignoring Case When Checking for Equality

In Python, checking for equality is case-sensitive, so two values that use different cases are not considered equal:

```python
car = 'Audi'
print(car == 'audi')
```

Output:

```
False
```

If case matters, this behavior is an advantage. But if case is not relevant and we only want to check the value of a variable, we can convert the value to lowercase before making the comparison:

```python
car = 'Audi'
print(car.lower() == 'audi')
```

Output:

```
True
```

This test would return `True` no matter how `'Audi'` is capitalized, because the comparison no longer distinguishes between uppercase and lowercase. The `lower()` method does not change the value originally stored in `car`, so you can make this kind of comparison without affecting the original variable:

```python
car = 'Audi'
print(car.lower() == 'audi')
print(car)
```

Output:

```
True
Audi
```

Websites use similar rules for the data users enter. For example, a site might use a conditional test like this to make sure every user has a truly unique username, not just a variation in the spelling of someone else's name. When someone submits a name, that new username is converted to lowercase and compared with the lowercase version of all existing usernames. In this check, a username such as `'John'` would be rejected if a variation of `'john'` is already in use.
