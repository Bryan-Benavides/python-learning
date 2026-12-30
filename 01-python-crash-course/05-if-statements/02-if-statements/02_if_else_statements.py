# Example 1: The if block runs when the test is true
age = 19
if age >= 18:
    print("You are old enough to vote!")
else:
    print("Sorry, you are too young to vote.")
# Output:
# You are old enough to vote!

# Example 2: The else block runs when the test is false
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")
# Output:
# Sorry, you are too young to vote.
# Please register to vote as soon as you turn 18!
