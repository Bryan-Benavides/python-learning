# Example 1: Convert the result of range() into a list
numbers = list(range(1, 6))
print(numbers)   # Output: [1, 2, 3, 4, 5]

# Example 2: Use a third argument as the step size to make a list of even numbers
even_numbers = list(range(2, 11, 2))
print(even_numbers)   # Output: [2, 4, 6, 8, 10]

# Example 3: Build a list of squares using a temporary variable
squares = []
for value in range(1, 11):
    square = value ** 2
    squares.append(square)
print(squares)   # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Example 4: Build the same list of squares without a temporary variable
squares = []
for value in range(1, 11):
    squares.append(value ** 2)
print(squares)   # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
