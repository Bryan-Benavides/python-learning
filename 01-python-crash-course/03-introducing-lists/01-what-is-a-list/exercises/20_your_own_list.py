# Exercise 3-3: Your Own List
# Think of your favorite mode of transportation, such as a motorcycle or a
# car, and make a list that includes several examples. Use your list to
# print a series of statements about these items, such as "I would like to
# own a Honda motorcycle."

# Create two lists: four sports cars and three motorcycles
sports_cars = ['Lamborghini Gallardo', 'Lamborghini Murciélago', 'Nissan Skyline GTR 34', 'BMW M3 GTR']
sports_motorcycles = ['Yamaha XSR700', 'Honda CB650R', 'Suzuki SV650']

# Print a statement for each vehicle using indexes (negative indexes count from the end)
messages = f"I will buy a {sports_cars[-1]}, I promise."  # BMW M3 GTR
print(messages)

messages = f"I will own a {sports_cars[-2]}, I promise."  # Nissan Skyline GTR 34
print(messages)

messages = f"My dream is to have a {sports_cars[1]}, and also a {sports_cars[0]}."  # Lamborghini Murciélago and Gallardo
print(messages)

messages = f"I will buy a {sports_motorcycles[1]}."  # Honda CB650R
print(messages)

messages = f"I will buy a {sports_motorcycles[0]} or a {sports_motorcycles[2]} for my dad, it's a promise."  # Yamaha XSR700 or Suzuki SV650
print(messages)

# Output:
# I will buy a BMW M3 GTR, I promise.
# I will own a Nissan Skyline GTR 34, I promise.
# My dream is to have a Lamborghini Murciélago, and also a Lamborghini Gallardo.
# I will buy a Honda CB650R.
# I will buy a Yamaha XSR700 or a Suzuki SV650 for my dad, it's a promise.
