# Example 1: Build a message with an f-string and a list value
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message = f"My first bicycle was a {bicycles[0].title()}."
print(message)   # Output: My first bicycle was a Trek.

# Example 2: Use a list value like any other variable
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
first_bicycle = bicycles[0].title()
print(f"I want to ride a {first_bicycle}.")   # Output: I want to ride a Trek.
