# Example 1: Print car names in title case
cars = ['audi', 'bmw', 'subaru', 'toyota']
for car in cars:
    print(car.title())
# Output:
# Audi
# Bmw
# Subaru
# Toyota

# Example 2: Use an if-else statement to handle one special value
cars = ['audi', 'bmw', 'subaru', 'toyota']
for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())
# Output:
# Audi
# BMW
# Subaru
# Toyota
