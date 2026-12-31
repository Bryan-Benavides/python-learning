# Looping Through All the Keys in a Dictionary

The `keys()` method is useful when we don't need to work with all the values in a dictionary. Let's loop through the `favorite_languages` dictionary to print the names of everyone who took the poll:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
for name in favorite_languages.keys():
    print(name.title())
```

This `for` loop tells Python to pull the keys from the `favorite_languages` dictionary and assign them one by one to the variable `name`. The output shows the names of everyone who responded to the poll:

```
Jen
Sarah
Edward
Phil
```

Looping through the keys is actually the default behavior when looping through a dictionary, so this code should have exactly the same output as writing:

```python
for name in favorite_languages:
```

instead of:

```python
for name in favorite_languages.keys():
```

You can use the `keys()` method explicitly if it makes your code more readable, or omit it if you prefer.

It's possible to access the value associated with any key we're interested in inside the loop by using the current key. Let's print a message for a couple of friends about the language they chose. We'll loop through the names in the dictionary as we did before, but when the name matches one of our friends, we'll display a message:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
friends = ['phil', 'sarah']
for name in favorite_languages.keys():
    print(f"Hi {name.title()}.")
    if name in friends:
        language = favorite_languages[name].title()
        print(f"\t{name.title()}, I see you love {language}!")
```

First, we make a list of the friends we want to print a message for. Inside the loop, we print each person's name. Next, we check whether the name (`name`) we're working with is in the list `friends`. If it is, we determine that person's favorite language using the dictionary name and the current value of `name` as the key. Then we print a special greeting, including a reference to their favorite language.

Everyone's name is printed, but only our friends receive a special message:

```
Hi Jen.
Hi Sarah.
    Sarah, I see you love C!
Hi Edward.
Hi Phil.
    Phil, I see you love Python!
```

We can also use the `keys()` method to find out whether a specific person took the poll. Let's see if Erin responded:

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")
```

The `keys()` method isn't just for loops. It actually returns a sequence of all the keys, and the `if` statement simply checks whether `'erin'` is in this list. Since she isn't, a message is printed inviting her to complete the poll:

```
Erin, please take our poll!
```
