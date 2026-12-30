# Example 1: Print the admission price directly in each block
age = 12
if age < 4:
    print("Your admission cost is $0.")
elif age < 18:
    print("Your admission cost is $25.")
else:
    print("Your admission cost is $40.")
# Output:
# Your admission cost is $25.

# Example 2: Set the price in the chain and print it once
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
else:
    price = 40
print(f"Your admission cost is ${price}.")
# Output:
# Your admission cost is $25.
