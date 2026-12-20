# Removing Prefixes from Strings

Removing prefixes is a very common task when working with strings. Take as an example a URL with the prefix `'https://'`. It is necessary to remove that prefix to focus on the part of the URL that users will enter in the address bar. Let's see how to do it:

```python
nostarch_url = 'https://nostarch.com'
nostarch_url = nostarch_url.removeprefix('https://')
print(nostarch_url)   # Output: nostarch.com
```

Write the variable name followed by a dot and then the `removeprefix()` method. In parentheses, write the prefix you want to remove from the original string.

Just like the whitespace removal methods, `removeprefix()` does not make any change to the original string. If you want to keep the new value with the prefix removed, you can reassign it to the original variable or assign it to a new variable:

```python
simple_url = nostarch_url.removeprefix('https://')
```

When you see a URL in an address bar and the `'https://'` part is not shown, the browser is likely using a method like `removeprefix()`.
