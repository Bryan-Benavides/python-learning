# Example 1: Always indent the line immediately after a for statement
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(magician)
# Output:
# alice
# david
# carolina

# Intentional error (commented so the file still runs):
# magicians = ['alice', 'david', 'carolina']
# for magician in magicians:
# print(magician)
#
# This raises:
# IndentationError: expected an indented block after 'for' statement on line 2
