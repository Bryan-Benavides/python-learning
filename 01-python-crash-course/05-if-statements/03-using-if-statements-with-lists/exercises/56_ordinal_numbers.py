# Exercise 5-11: Ordinal Numbers
# Ordinal numbers indicate their position in a list, such as 1st, 2nd, etc.
# In English, most end in th, except 1, 2, and 3, which end in st, nd, and
# rd, respectively.
# - Store the numbers 1 through 9 in a list.
# - Loop through the list.
# - Use an if-elif-else chain inside the loop to print the proper English
#   ending for each number. The output should be "1st 2nd 3rd 4th 5th 6th
#   7th 8th 9th", and each result should appear on a separate line.

# Store the numbers from 1 through 9 in a list.
ordinal_numbers = list(range(1, 10))

# Print the proper English ordinal ending for each number.
for ordinal_number in ordinal_numbers:
    if ordinal_number == 1:
        print("1st")
    elif ordinal_number == 2:
        print("2nd")
    elif ordinal_number == 3:
        print("3rd")
    else:
        print(f"{ordinal_number}th")

# Output:
# 1st
# 2nd
# 3rd
# 4th
# 5th
# 6th
# 7th
# 8th
# 9th
