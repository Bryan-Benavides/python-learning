# Example 1: f-string combining two variables
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)   # Output: ada lovelace

# Example 2: f-string with title() method inside a greeting
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")   # Output: Hello, Ada Lovelace!

# Example 3: f-string assigned to a variable, then printed
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
message = f"Hello, {full_name.title()}!"
print(message)   # Output: Hello, Ada Lovelace!
