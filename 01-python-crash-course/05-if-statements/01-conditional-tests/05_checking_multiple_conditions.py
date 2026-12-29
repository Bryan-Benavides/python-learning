# Example 1: Use and to require both conditions to be true
age_0 = 22
age_1 = 18
print(age_0 >= 21 and age_1 >= 21)   # Output: False

age_1 = 22
print(age_0 >= 21 and age_1 >= 21)   # Output: True

# Example 2: Use or to require at least one condition to be true
age_0 = 22
age_1 = 18
print(age_0 >= 21 or age_1 >= 21)   # Output: True

age_0 = 18
print(age_0 >= 21 or age_1 >= 21)   # Output: False

# Example 3: Combine comparisons in an if statement
age = 20
if age >= 18 and age < 21:
    print("You are between 18 and 20 years old.")
# Output:
# You are between 18 and 20 years old.
