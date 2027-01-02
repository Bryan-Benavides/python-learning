# Exercise 6-9: Favorite Places
# Make a dictionary called favorite_places. Think of three names to use as
# keys in the dictionary, and store one to three favorite places for each
# person. To make this exercise a bit more interesting, ask some friends to
# share some of their favorite places. Loop through the dictionary, and
# print each person's name and their favorite places.

favorite_places = {
    'Maria': 'Londres',
    'Jose': 'Paris',
    'Frank': 'Hamburgo',
}

for name, place in favorite_places.items():
    print(f"Su nombre es: {name}")
    print(f"Y su lugar favorito es: {place}\n")
