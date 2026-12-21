# Example 1: rstrip() removes trailing whitespace temporarily
favorite_language = 'python '
print(favorite_language.rstrip())   # Output: python
print(favorite_language)            # Output: 'python ' 

# Example 2: Permanently remove trailing whitespace by reassigning
favorite_language = 'python '
favorite_language = favorite_language.rstrip()
print(favorite_language)   # Output: python

# Example 3: lstrip() removes leading whitespace, strip() removes both sides
favorite_language = ' python '
print(favorite_language.rstrip())   # Output: ' python'
print(favorite_language.lstrip())   # Output: 'python '
print(favorite_language.strip())    # Output: python
