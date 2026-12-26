# Example 1: Do not indent code that should run after the loop
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")
print("Thank you everyone, that was a great magic show!")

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
# Thank you everyone, that was a great magic show!


# Intentional logical error (commented so the file shows the correct version):
# magicians = ['alice', 'david', 'carolina']
# for magician in magicians:
#     print(f"{magician.title()}, that was a great trick!")
#     print(f"I can't wait to see your next trick, {magician.title()}.\n")
#     print("Thank you everyone, that was a great magic show!")
#
# Wrong output:
# Alice, that was a great trick!
# I can't wait to see your next trick, Alice.
#
# Thank you everyone, that was a great magic show!
# David, that was a great trick!
# I can't wait to see your next trick, David.
#
# Thank you everyone, that was a great magic show!
# Carolina, that was a great trick!
# I can't wait to see your next trick, Carolina.
#
# Thank you everyone, that was a great magic show!
#
# The thank-you message repeats once for each magician because it is indented.
