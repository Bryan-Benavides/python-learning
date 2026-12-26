# Example 1: Code after a for loop runs only once
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")
print("Thank you, everyone. That was a great magic show!")
# Output:
# Alice, that was a great trick!
# I can't wait to see your next trick, Alice.
#
# David, that was a great trick!
# I can't wait to see your next trick, David.
#
# Carolina, that was a great trick!
# I can't wait to see your next trick, Carolina.
#
# Thank you, everyone. That was a great magic show!

# Example 2: Summarize the list after the loop finishes
cats = ['whiskers', 'mittens', 'luna']
for cat in cats:
    print(f"Hello, {cat.title()}!")
print(f"There are {len(cats)} cats in total.")
# Output:
# Hello, Whiskers!
# Hello, Mittens!
# Hello, Luna!
# There are 3 cats in total.
