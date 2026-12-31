# Exercise 6-5: Rivers
# Make a dictionary containing three important rivers and the country each
# one flows through. One key-value pair could be 'nile': 'egypt'.
# - Use a loop to print a sentence about each river, such as "The Nile flows
#   through Egypt."
# - Use a loop to print the name of each river included in the dictionary.
# - Use a loop to print the name of each country included in the dictionary.

# Store three important rivers and the countries they flow through.
rivers = {
    'nile': 'egypt',
    'amazon': 'brazil',
    'yangtze': 'china',
}

# Print a sentence about each river and the country it flows through.
print("The most important rivers in the world and their countries of origin.")
for river, country in rivers.items():
    print(f"The {river.title()} flows through {country.title()}.")

# Print only the names of the rivers.
print("\nThe three most important rivers in the world.")
for river in rivers.keys():
    print(river.title())

# Print only the names of the countries.
print(
    "\nThe three countries that contain the most important rivers "
    "in the world."
)
for country in rivers.values():
    print(country.title())

# Output:
# The most important rivers in the world and their countries of origin.
# The Nile flows through Egypt.
# The Amazon flows through Brazil.
# The Yangtze flows through China.
#
# The three most important rivers in the world.
# Nile
# Amazon
# Yangtze
#
# The three countries that contain the most important rivers in the world.
# Egypt
# Brazil
# China
