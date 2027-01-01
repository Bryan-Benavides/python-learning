# Example 1: Store dictionaries inside a dictionary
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
# Output:
#
# Username: aeinstein
#     Full name: Albert Einstein
#     Location: Princeton
#
# Username: mcurie
#     Full name: Marie Curie
#     Location: Paris

# Example 2: Handle user dictionaries with different keys
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
    },
    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'field': 'physics',
    },
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    print(f"\tFull name: {full_name.title()}")
    location = user_info.get('location')
    field = user_info.get('field')
    if location:
        print(f"\tLocation: {location.title()}")
    elif field:
        print(f"\tField: {field.title()}")
# Output:
#
# Username: aeinstein
#     Full name: Albert Einstein
#     Location: Princeton
#
# Username: mcurie
#     Full name: Marie Curie
#     Field: Physics
