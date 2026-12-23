# Example 1: Remove the first item with del
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']
del motorcycles[0]
print(motorcycles)   # Output: ['yamaha', 'suzuki']

# Example 2: Remove the second item with del
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']
del motorcycles[1]
print(motorcycles)   # Output: ['honda', 'suzuki']

# Example 3: Pop the last item and keep using its value
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']
popped_motorcycle = motorcycles.pop()
print(motorcycles)   # Output: ['honda', 'yamaha']
print(popped_motorcycle)   # Output: suzuki

# Example 4: Use the popped value in a message
motorcycles = ['honda', 'yamaha', 'suzuki']
last_owned = motorcycles.pop()
print(f"The last motorcycle I owned was a {last_owned.title()}.")   # Output: The last motorcycle I owned was a Suzuki.

# Example 5: Pop the first item by index
motorcycles = ['honda', 'yamaha', 'suzuki']
first_owned = motorcycles.pop(0)
print(f"The first motorcycle I owned was a {first_owned.title()}.")   # Output: The first motorcycle I owned was a Honda.

# Example 6: Remove an item by value
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki', 'ducati']
motorcycles.remove('ducati')
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']

# Example 7: Use a variable to remove an item and explain why
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki', 'ducati']
too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']
print(f"\nA {too_expensive.title()} is too expensive for me.")   # Output: (blank line) A Ducati is too expensive for me.
