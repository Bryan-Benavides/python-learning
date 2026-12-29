# Checking Whether a Value Is Not in a List

The keyword `not in` checks whether a value does **not** appear in a list. It is the opposite of `in`:

```python
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'
print(user not in banned_users)
print('andrew' not in banned_users)
```

Output:

```
True
False
```

`not in` is useful for checking that a value is allowed or available before taking an action:

```python
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
```

Output:

```
Marie, you can post a response if you wish.
```
