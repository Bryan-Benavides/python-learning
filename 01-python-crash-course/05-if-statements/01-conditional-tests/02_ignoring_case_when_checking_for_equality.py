# Example 1: A direct comparison treats uppercase and lowercase differently
car = 'Audi'
print(car == 'audi')   # Output: False

# Example 2: Use lower() to compare without caring about case
print(car.lower() == 'audi')   # Output: True
print(car)   # Output: Audi

# Example 3: Use the comparison in an if statement
if car.lower() == 'audi':
    print("The car is an Audi.")   # Output: The car is an Audi.
