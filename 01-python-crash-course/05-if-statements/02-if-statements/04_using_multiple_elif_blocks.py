# Example 1: A child younger than 4 enters free
age = 3
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission cost is ${price}.")
# Output:
# Your admission cost is $0.

# Example 2: A person between 4 and 17 pays $25
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission cost is ${price}.")
# Output:
# Your admission cost is $25.

# Example 3: An adult between 18 and 64 pays $40
age = 40
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission cost is ${price}.")
# Output:
# Your admission cost is $40.

# Example 4: A senior citizen pays $20
age = 70
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission cost is ${price}.")
# Output:
# Your admission cost is $20.
