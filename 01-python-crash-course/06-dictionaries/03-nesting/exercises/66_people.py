# Exercise 6-7: People
# Start with the program you wrote for Exercise 6-1. Make two new
# dictionaries representing different people, and store all three
# dictionaries in a list called people. Loop through your list of people. As
# you loop through the list, print everything you know about each person.

person_0 = {
    'first_name': 'wilberth',
    'last_name': 'lopez',
    'age': '21',
    'city': 'managua',
}

person_1 = {
    'first_name': 'john',
    'last_name': 'doe',
    'age': '30',
    'city': 'new york',
}

person_2 = {
    'first_name': 'jane',
    'last_name': 'smith',
    'age': '25',
    'city': 'los angeles',
}

people = [person_0, person_1, person_2]

for person in people:
    print(f"Su primer nombre es: {person['first_name'].title()}.")
    print(f"Su apellido es: {person['last_name'].title()}.")
    print(f"Tiene una edad de: {person['age']} años.")
    print(f"Vive en la ciudad de: {person['city'].title()}\n")