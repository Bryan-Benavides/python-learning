# Using Variables in Strings

In some situations, you will want to use a variable value inside a string. For example, you might want two variables to represent a first name and a last name, respectively, and combine those values to display someone's full name:

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)
```

To insert the value of a variable in a string, place the letter `f` just before opening the quotes. Put the name or names of any variable you want to use inside the string within curly braces. Python will replace each variable with its value when the string is displayed.

These strings are called "f-strings". The "f" stands for "format" because Python formats the string by replacing the name of any variable between braces with its value. This would be the output of the previous code:

```
ada lovelace
```

We can do many things with f-strings. For example, we can use them to compose complete messages using the information associated with a variable, as shown here:

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")
```

We use the full name in a sentence that greets the user. The `title()` method changes the name to title case. This code returns a simple greeting, but with proper formatting:

```
Hello, Ada Lovelace!
```

We can also use f-strings to compose a message and then assign the full message to a variable:

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
message = f"Hello, {full_name.title()}!"
print(message)
```

This code also displays the message `Hello, Ada Lovelace!`, but assigning the message to a variable makes the final `print()` call much simpler.
