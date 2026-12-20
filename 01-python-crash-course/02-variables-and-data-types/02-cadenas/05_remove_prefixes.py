# Example 1: Remove 'https://' prefix from a URL
nostarch_url = 'https://nostarch.com'
nostarch_url = nostarch_url.removeprefix('https://')
print(nostarch_url)   # Output: nostarch.com

# Example 2: removeprefix() does not modify the original string unless reassigned
url = 'https://python.org'
simple_url = url.removeprefix('https://')
print(url)            # Output: https://python.org
print(simple_url)     # Output: python.org
