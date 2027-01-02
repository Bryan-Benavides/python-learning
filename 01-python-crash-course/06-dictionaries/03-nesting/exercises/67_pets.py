# Exercise 6-8: Pets
# Make several dictionaries, where each dictionary represents a different
# pet. In each dictionary, include the kind of animal and the owner's name.
# Store these dictionaries in a list called pets. Next, loop through your
# list and as you do, print everything you know about each pet.

pet_1 = {
    'tipo de animal': 'perro',
    'nombre del dueño': 'richard',
}

pet_2 = {
    'tipo de animal': 'gato',
    'nombre del dueño': 'deric',
}

pet_3 = {
    'tipo de animal': 'loro',
    'nombre del dueño': 'eydan',
}

pets = [pet_1, pet_2, pet_3]

for pet in pets:
    print(f"Es un {pet['tipo de animal']}, y su dueño es {pet['nombre del dueño'].title()}")
