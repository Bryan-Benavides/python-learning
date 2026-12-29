# Example 1: Check whether a value is not in a list
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'
print(user not in banned_users)          # Output: True
print('andrew' not in banned_users)      # Output: False

# Example 2: Use not in with an if statement
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
# Output:
# Marie, you can post a response if you wish.
