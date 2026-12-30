# Example 1: Print a message when the condition is true
age = 19
if age >= 18:
    print("You are old enough to vote!")
# Output:
# You are old enough to vote!

# Example 2: Run every line in the indented block
age = 19
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
# Output:
# You are old enough to vote!
# Have you registered to vote yet?

# Example 3: The condition is false, so nothing is printed
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
# Output: (no output)
