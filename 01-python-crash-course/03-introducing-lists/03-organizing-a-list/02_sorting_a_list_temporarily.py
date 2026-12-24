# Example 1: Display a list in sorted order without changing the original
cars = ['bmw', 'audi', 'toyota', 'subaru']
print("Here is the original list:")   # Output: Here is the original list:
print(cars)   # Output: ['bmw', 'audi', 'toyota', 'subaru']

print("\nHere is the sorted list:")   # Output: (blank line) Here is the sorted list:
print(sorted(cars))   # Output: ['audi', 'bmw', 'subaru', 'toyota']

print("\nHere is the original list again:")   # Output: (blank line) Here is the original list again:
print(cars)   # Output: ['bmw', 'audi', 'toyota', 'subaru']

# Example 2: Display a list in reverse alphabetical order without changing it
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(sorted(cars, reverse=True))   # Output: ['toyota', 'subaru', 'bmw', 'audi']
print(cars)   # Output: ['bmw', 'audi', 'toyota', 'subaru']
