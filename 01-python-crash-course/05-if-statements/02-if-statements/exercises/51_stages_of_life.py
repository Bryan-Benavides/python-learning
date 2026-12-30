# Exercise 5-6: Stages of Life
# Write an if-elif-else chain to determine a person's stage of life. Assign a
# value to the variable age and:
# - If the person is less than 2 years old, print a message saying they are a
#   baby.
# - If the person is between 2 and 4 years old, print a message saying they
#   are a toddler.
# - If the person is at least 4 years old but less than 13, print a message
#   saying they are a kid.
# - If the person is at least 13 years old but less than 20, print a message
#   saying they are a teenager.
# - If the person is at least 20 years old but not yet 65, print a message
#   saying they are an adult.
# - If the person is 65 years old or older, print a message saying they are
#   over 65 years old.

# Set age to 10 to show the "kid" branch
age = 10

if age < 2:
    print("You are a baby")
elif age < 4:
    print("You are a toddler")
elif age < 13:
    print("You are a kid")
elif age < 20:
    print("You are a teenager")
elif age < 65:
    print("You are an adult")
else:
    print("You are over 65 years old")

# You can skip the else statement and specify the condition with an elif
# elif age >= 65:
#     print("You are over 65 years old")

# Output:
# You are a kid
