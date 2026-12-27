# Exercise 4-8: Cubes
# A number raised to the third power is a cube. For example, the cube of 2 is
# written as 2**3 in Python. Make a list of the first 10 cubes (that is, the
# cube of each integer from 1 through 10) and use a for loop to print out the
# value of each cube.

# Cube each number from 1 to 10 and append it directly to the list
cubes = []
for number in range(1, 11):
    cubes.append(number ** 3)

# Print each cube in the list
for cube in cubes:
    print(cube)
# Output:
# 1
# 8
# 27
# 64
# 125
# 216
# 343
# 512
# 729
# 1000

# Alternative approach: store the cube in a temporary variable before appending
cubes = []
for number in range(1, 11):
    cube = number ** 3
    cubes.append(cube)

# Print each cube from the second list
for cube in cubes:
    print(cube)
# Output:
# 1
# 8
# 27
# 64
# 125
# 216
# 343
# 512
# 729
# 1000
