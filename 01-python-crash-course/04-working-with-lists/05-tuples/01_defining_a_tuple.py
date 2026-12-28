# Example 1: Define a tuple and access its elements by index
dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])
# Output:
# 200
# 50

# Example 2: A tuple with one element needs a trailing comma
my_t = (3,)
print(my_t)
# Output:
# (3,)

# Trying to change a tuple raises a TypeError:
# dimensions = (200, 50)
# dimensions[0] = 250
# TypeError: 'tuple' object does not support item assignment
