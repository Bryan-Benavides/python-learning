# A Dictionary in a Dictionary

We can nest a dictionary inside another, but if we do, the code can get complicated quickly. For example, if we have several users for a website, each with a unique username, we can use those usernames as keys in a dictionary. Then we can store information about each user by using a dictionary as the value associated with their username. In the following listing, we store three pieces of information about each user: first name, last name, and location. We'll access this information by looping through the usernames and the dictionary of information associated with each username:

```python
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
    },
    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
    },
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']

    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")
```

First, we define a dictionary called `users` with two keys: one for each username, `'aeinstein'` and `'mcurie'`. The value associated with each key is a dictionary that includes the user's first name, last name, and location. Next, we loop through the `users` dictionary. Python assigns each key to the variable `username`, and the dictionary associated with each key is assigned to the variable `user_info`. Once inside the main dictionary's loop, we print the username.

Then we start accessing the inner dictionary. The variable `user_info`, which contains the user's information dictionary, has three keys: `'first'`, `'last'`, and `'location'`. We use each key to generate a neatly formatted full name and location for each person and then print a summary of what we know about each user:

```

Username: aeinstein
    Full name: Albert Einstein
    Location: Princeton

Username: mcurie
    Full name: Marie Curie
    Location: Paris
```

Notice that the structure of each user's dictionary is identical. Although Python doesn't require this structure, it makes working with nested dictionaries easier. If each user's dictionary had different keys, the code inside the `for` loop would be more complicated.
