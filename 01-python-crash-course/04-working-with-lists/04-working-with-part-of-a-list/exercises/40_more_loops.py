# Exercise 4-12: More Loops
# All versions of the foods example in this section have avoided using for
# loops when printing to save space. Choose one version of the foods example
# and write two for loops to print each list of foods.

# Use the version that appends a different food to each list
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

my_foods.append('cannoli')
friend_foods.append('ice cream')

# Print each food in my list
print("My favorite foods are:")
for my_food in my_foods:
    print(my_food)
# Output:
# My favorite foods are:
# pizza
# falafel
# carrot cake
# cannoli

# Print each food in my friend's list
print("\nMy friend's favorite foods are:")
for friend_food in friend_foods:
    print(friend_food)
# Output:
#
# My friend's favorite foods are:
# pizza
# falafel
# carrot cake
# ice cream
