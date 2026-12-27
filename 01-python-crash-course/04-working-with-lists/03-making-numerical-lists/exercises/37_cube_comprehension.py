# Exercise 4-9: Cube Comprehension
# Use a list comprehension to generate a list of the first 10 cubes.

# Build a list of the first 10 cubes with a list comprehension
cubes = [number ** 3 for number in range(1, 11)]
print(cubes)   # Output: [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]

# Optional: print each cube on its own line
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
