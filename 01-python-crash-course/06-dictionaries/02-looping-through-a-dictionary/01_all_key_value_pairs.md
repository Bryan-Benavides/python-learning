# Looping Through All Key-Value Pairs

Before exploring the different approaches to looping, let's consider a new dictionary designed to store information about a website user. The following dictionary will store a person's username, first name, and last name:

```python
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
}
```

You can access any piece of information in `user_0` by putting into practice what you learned in this chapter. But what if we wanted to see everything in this dictionary? To do that, we could loop through it with a `for` loop:

```python
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
}
for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"Value: {value}")
```

To write a `for` loop for a dictionary, we create names for the two variables that will hold the key and the value of each pair. You can choose any name you want for these two variables. This code will work even if we use abbreviations for the variable names, like this:

```python
for k, v in user_0.items():
```

The second half of the `for` statement includes the name of the dictionary followed by the `items()` method, which returns a sequence of key-value pairs. Then the `for` loop assigns each of these pairs to the two variables provided. In the previous example, we used variables to print each key, followed by the associated value. The `"\n"` in the first `print()` call ensures that a blank line is inserted before each key-value pair in the output:

```

Key: username
Value: efermi

Key: first
Value: enrico

Key: last
Value: fermi
```

Looping through all key-value pairs works especially well in dictionaries like the `favorite_languages` example, which stores the same kind of information for several different keys. If we loop through the `favorite_languages` dictionary, we'll get the name of each person included in the dictionary and their favorite programming language. Because the keys always refer to a person's name and the value is always a language, we'll use the variables `name` and `language` in the loop instead of `key` and `value`. This makes it easier to understand what is happening inside the loop:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")
```

This code tells Python to loop through each key-value pair in the dictionary. As it goes through each pair, the key is assigned to the variable `name` and the value to the variable `language`. These descriptive names make it much easier to see what the `print()` call is doing.

Now, with a few lines of code, we can display all the information from the poll:

```
Jen's favorite language is Python.
Sarah's favorite language is C.
Edward's favorite language is Rust.
Phil's favorite language is Python.
```

This kind of loop would also work if the dictionary stored thousands or millions of people.
