# Example 1: Append an item to the end of a list
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']
motorcycles.append('ducati')
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki', 'ducati']

# Example 2: Build a list dynamically with append()
motorcycles = []
motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')
print(motorcycles)   # Output: ['honda', 'yamaha', 'suzuki']

# Example 3: Insert an item at the beginning of a list
motorcycles = ['honda', 'yamaha', 'suzuki']
motorcycles.insert(0, 'ducati')
print(motorcycles)   # Output: ['ducati', 'honda', 'yamaha', 'suzuki']
