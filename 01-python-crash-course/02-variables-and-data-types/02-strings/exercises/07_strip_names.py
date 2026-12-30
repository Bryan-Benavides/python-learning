# Exercise 2-7: Stripping Names
# Use a variable to represent a person's name and include some whitespace characters
# at the beginning and end of the name. Make sure to use each combination of "\t" and "\n"
# at least once. Print the name once so the whitespace around it is displayed.
# Then print the name using each of the three functions we've seen: lstrip(), rstrip() and strip().

# Store a name with leading and trailing whitespace
name = "\n\t Scott \n\t"

# Print the name with the whitespace visible
print(name)

# Remove whitespace only from the left
print(name.lstrip())

# Remove whitespace only from the right
print(name.rstrip())

# Remove whitespace from both ends
print(name.strip())

# Output:
#
# 	 Scott 
# 	
# Scott 
# 	
#
# 	 Scott
# Scott
