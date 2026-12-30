# Extra Exercise: Tuple Statistics
# Make a tuple containing five numbers of your choice. Use min(), max(), and
# sum() to inspect the values in the tuple. Then use a for loop to print each
# number in the tuple.

# Store five numbers in a tuple
numbers = (3, 11, 9, 8, 10)

# Inspect the tuple with min(), max(), and sum()
print(f"This is the tuple: {numbers}\n")

print(f"Minimum number in the tuple: {min(numbers)}\n")
print(f"Maximum number in the tuple: {max(numbers)}\n")
print(f"Total sum of the numbers in the tuple: {sum(numbers)}\n")

# Print each value in the tuple with a for loop
print("All the values in the tuple:")
for number in numbers:
    print(number)

# Output:
# This is the tuple: (3, 11, 9, 8, 10)
#
# Minimum number in the tuple: 3
#
# Maximum number in the tuple: 11
#
# Total sum of the numbers in the tuple: 41
#
# All the values in the tuple:
# 3
# 11
# 9
# 8
# 10
