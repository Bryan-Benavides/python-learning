# Example 1: Use get() to provide a default value for a missing key
alien_0 = {'color': 'green', 'speed': 'slow'}
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
# Output: No point value assigned.

# Example 2: get() returns the stored value when the key exists
alien_0 = {'color': 'green', 'points': 5}
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)   # Output: 5

# Example 3: Without a default value, get() returns None for a missing key
alien_0 = {'color': 'green', 'speed': 'slow'}
point_value = alien_0.get('points')
print(point_value)   # Output: None

# Intentional error (commented so the file still runs):
# alien_0 = {'color': 'green', 'speed': 'slow'}
# print(alien_0['points'])
#
# This raises:
# KeyError: 'points'
