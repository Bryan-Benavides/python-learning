# Exercise 2-7: Stripping Names
# Use a variable to represent a person's name and include some whitespace characters
# at the beginning and end of the name. Make sure to use each combination of "\t" and "\n"
# at least once. Print the name once so the whitespace around it is displayed.
# Then print the name using each of the three functions we've seen: lstrip(), rstrip() and strip().

name = "\n\t Scott \n\t"

print(name)

print(name.lstrip()) # Use lstrip()
print(name.rstrip()) # Use rstrip()
print(name.strip())  # Use strip()
