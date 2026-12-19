# Example 1: A variable is a label referencing a value
message = "Hello Python world!"
print(message)   # Output: Hello Python world!

# Example 2: Reassigning the label to a new value
message = "Hello Python Crash Course world!"
print(message)   # Output: Hello Python Crash Course world!

# Example 3: Two labels can reference the same value
greeting = message
print(greeting)  # Output: Hello Python Crash Course world!

# Example 4: Changing one label does not affect the other
message = "Goodbye!"
print(message)   # Output: Goodbye!
print(greeting)  # Output: Hello Python Crash Course world!
