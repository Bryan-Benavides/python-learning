# Changing Case in Strings

One of the simplest tasks you can do with strings is change the case of the words they contain. Look at the following code and try to determine what is happening:

```python
name = "ada lovelace"
print(name.title())
```

Save the file as `name.py` and run it. You should see this output:

```
Ada Lovelace
```

In this example, the variable `name` refers to the lowercase string `"ada lovelace"`. The method `title()` appears after the variable in the `print()` call. A method is an action Python can perform on data. The dot (`.`) behind `name` in `name.title()` tells Python to apply the `title()` method to the variable `name`. Every method is followed by a pair of parentheses because methods usually require additional information to do their job. That information goes between the parentheses. The `title()` function does not need additional information, so the parentheses are empty.

The `title()` method changes each word to title case, with an initial capital letter in every word. This is useful because we often want to think of a name as a piece of information. For example, we might want our program to recognize the input values `Ada`, `ADA`, and `ada` as the same name and display all of them as `Ada`.

There are many other useful methods for working with case. For example, we can change a string to all uppercase or all lowercase:

```python
name = "Ada Lovelace"
print(name.upper())
print(name.lower())
```

This will show:

```
ADA LOVELACE
ada lovelace
```

The `lower()` method is especially useful for storing data. As a rule, you should not trust the uppercase letters your users use, so you can convert strings to lowercase before saving them. Later, when displaying the information, you can use the formatting that makes the most sense for each string.
