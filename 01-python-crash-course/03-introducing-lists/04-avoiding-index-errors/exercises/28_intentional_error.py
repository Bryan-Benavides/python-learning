# Exercise 3-11: Intentional Error
# If you have not received an index error in one of your programs yet, try
# to make one happen. Change an index in one of your programs to produce an
# index error. Make sure you correct the error before closing the program.

sports_cars = ['Lamborghini Gallardo', 'Lamborghini Murciélago', 'Nissan Skyline GTR 34', 'BMW M3 GTR']
sports_motorcycles = ['Yamaha XSR700', 'Honda CB650R', 'Suzuki SV650']

# Note: To test either intentional error, remove the # at the beginning of
# the corresponding commented print() line and run the program again.

# Intentional error: this list has 4 items (indices 0 to 3), so index 4 does not exist.
# Uncommenting the next line raises IndexError: list index out of range.
# print(sports_cars[4])

# Corrected index: the fourth item is at index 3
print(sports_cars[3])   # Output: BMW M3 GTR

# Intentional error: this list has 3 items (indices 0 to 2), so index 3 does not exist.
# Uncommenting the next line raises IndexError: list index out of range.
# print(sports_motorcycles[3])

# Corrected index: index -1 always returns the last item in the list
print(sports_motorcycles[-1])   # Output: Suzuki SV650
