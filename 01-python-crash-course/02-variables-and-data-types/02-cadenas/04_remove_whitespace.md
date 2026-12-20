# Removing Whitespace from Strings

Too much whitespace can be confusing in a program. To programmers, `'python'` and `'python '` look similar; however, to a program, they are two different strings. Python detects the extra space in `'python '` and considers it important, unless told otherwise.

It is important to think about whitespace because, often, we will want to compare two strings to determine if they are equal. A clear example could involve checking people's usernames when they register on a website. An extra space can be confusing in much simpler situations too. Fortunately, Python makes it easy to remove leftover whitespace from user input data.

Python can search for extra whitespace on the right and left of a string. To make sure there is no whitespace on the right, we will use the `rstrip()` method:

```python
favorite_language = 'python '
print(favorite_language.rstrip())   # Output: python
print(favorite_language)            # Output: python 
```

The value associated with `favorite_language` contains extra whitespace at the end of the string. When we ask Python for this value in a terminal session, we see the space at the end of the value. When the `rstrip()` method acts on the variable `favorite_language`, that extra space disappears. However, it is only removed temporarily. If we ask for the value of `favorite_language` again, we will see that the string is exactly the same as when it was entered, including the extra space.

To permanently remove a whitespace from a string, we must associate the modified value with the variable name:

```python
favorite_language = 'python '
favorite_language = favorite_language.rstrip()
print(favorite_language)   # Output: python
```

To remove whitespace from the string, remove it from the right side of the string and associate the new value with the original variable. It is often necessary to change the value of a variable in programming. This is how you can update the value of a variable when a program runs or in response to user input.

You can also remove whitespace from the left side of a string with the `lstrip()` method, or on both sides at the same time with `strip()`:

```python
favorite_language = ' python '
print(favorite_language.rstrip())   # Output: ' python'
print(favorite_language.lstrip())   # Output: 'python '
print(favorite_language.strip())    # Output: python
```

In this example, we start with a value that has whitespace at the beginning and end. Then, we remove the extra space on the right, on the left, and on both sides. Experimenting with these functions will help you become familiar with string manipulation. In the real world, these removal functions are often used to clean user input before saving it in a program.
