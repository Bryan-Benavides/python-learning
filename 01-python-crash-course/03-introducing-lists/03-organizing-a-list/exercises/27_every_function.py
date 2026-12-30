# Exercise 3-10: Every Function
# Think of something you could store in a list. For example, you could make
# a list of mountains, rivers, countries, cities, languages, or anything
# else you would like. Write a program that creates a list containing these
# items and then uses each function introduced in this chapter at least once.

# Create a list of countries in lowercase
countries = ['nicaragua', 'argentina', 'brazil', 'colombia', 'spain', 'germany', 'italy']
print(f"This is the original order of the list: {countries}\n")

# Modify an element by index: replace Spain (index 4) with France
countries[4] = 'france'
print(f"After modifying an element by index: {countries}\n")

# append(): add an element at the end of the list
countries.append('canada')
print(f"After append('canada'): {countries}\n")

# insert(): add an element at a specific position (the beginning, index 0)
countries.insert(0, 'peru')
print(f"After insert(0, 'peru'): {countries}\n")

# remove(): remove the first item with a specific value
countries.remove('italy')
print(f"After remove('italy'): {countries}\n")

# pop(): remove the last item and keep its value
popped_country = countries.pop()
print(f"After pop(), we removed the last country: {popped_country}")
print(f"The list is now: {countries}\n")

# pop(0): remove the item at index 0 and keep its value
popped_country = countries.pop(0)
print(f"After pop(0), we removed the first country: {popped_country}")
print(f"The list is now: {countries}\n")

# del: remove an item by its index
del countries[1]
print(f"After del countries[1]: {countries}\n")

# sort(): sort the list permanently in alphabetical order
countries.sort()
print(f"After sort() in alphabetical order: {countries}\n")

# sort(reverse=True): sort the list permanently in reverse alphabetical order
countries.sort(reverse=True)
print(f"After sort(reverse=True) in reverse alphabetical order: {countries}\n")

# sorted(): display the list in alphabetical order without changing it
print(f"Temporarily sorted in alphabetical order: {sorted(countries)}")
print(f"The stored list keeps the last permanent order: {countries}\n")

# sorted(reverse=True): display the list in reverse alphabetical order temporarily
print(f"Temporarily sorted in reverse alphabetical order: {sorted(countries, reverse=True)}")
print(f"The stored list still keeps the last permanent order: {countries}\n")

# reverse(): reverse the order of the list permanently
countries.reverse()
print(f"After reverse(), the order is permanently reversed: {countries}\n")

# reverse() again: return the list to its previous order
countries.reverse()
print(f"After reverse() again, the list returns to its previous order: {countries}\n")

# len(): find the number of items in the list
print(f"The list contains {len(countries)} items.")

# Output:
# This is the original order of the list: ['nicaragua', 'argentina', 'brazil', 'colombia', 'spain', 'germany', 'italy']
#
# After modifying an element by index: ['nicaragua', 'argentina', 'brazil', 'colombia', 'france', 'germany', 'italy']
#
# After append('canada'): ['nicaragua', 'argentina', 'brazil', 'colombia', 'france', 'germany', 'italy', 'canada']
#
# After insert(0, 'peru'): ['peru', 'nicaragua', 'argentina', 'brazil', 'colombia', 'france', 'germany', 'italy', 'canada']
#
# After remove('italy'): ['peru', 'nicaragua', 'argentina', 'brazil', 'colombia', 'france', 'germany', 'canada']
#
# After pop(), we removed the last country: canada
# The list is now: ['peru', 'nicaragua', 'argentina', 'brazil', 'colombia', 'france', 'germany']
#
# After pop(0), we removed the first country: peru
# The list is now: ['nicaragua', 'argentina', 'brazil', 'colombia', 'france', 'germany']
#
# After del countries[1]: ['nicaragua', 'brazil', 'colombia', 'france', 'germany']
#
# After sort() in alphabetical order: ['brazil', 'colombia', 'france', 'germany', 'nicaragua']
#
# After sort(reverse=True) in reverse alphabetical order: ['nicaragua', 'germany', 'france', 'colombia', 'brazil']
#
# Temporarily sorted in alphabetical order: ['brazil', 'colombia', 'france', 'germany', 'nicaragua']
# The stored list keeps the last permanent order: ['nicaragua', 'germany', 'france', 'colombia', 'brazil']
#
# Temporarily sorted in reverse alphabetical order: ['nicaragua', 'germany', 'france', 'colombia', 'brazil']
# The stored list still keeps the last permanent order: ['nicaragua', 'germany', 'france', 'colombia', 'brazil']
#
# After reverse(), the order is permanently reversed: ['brazil', 'colombia', 'france', 'germany', 'nicaragua']
#
# After reverse() again, the list returns to its previous order: ['nicaragua', 'germany', 'france', 'colombia', 'brazil']
#
# The list contains 5 items.
