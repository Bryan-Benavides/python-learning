# Avoiding Syntax Errors with Strings

One type of error you will encounter frequently is the syntax error. These errors occur when Python does not recognize a section of a program as valid Python code. For example, if we use an apostrophe inside single quotes, we will get an error. This happens because Python interprets what is between the first quote and the apostrophe as a string, and then tries to interpret the rest of the text as Python code, which produces the error.

Let's see how to use single and double quotes correctly. Save this program as `apostrophe.py` and run it:

```python
message = "One of Python's strengths is its diverse community."
print(message)
```

The apostrophe appears inside a pair of double quotes, so the Python interpreter has no problem reading the string correctly:

```
One of Python's strengths is its diverse community.
```

However, if we use single quotes, Python cannot identify where the string should end:

```python
message = 'One of Python's strengths is its diverse community.'
print(message)
```

This produces the following output:

```
File "apostrophe.py", line 1
    message = 'One of Python's strengths is its diverse community.'
                                          ^
SyntaxError: invalid syntax
```

In the output, we see that the error occurs right after the final single quote. This syntax error indicates that the interpreter does not recognize something as valid Python code, and the problem could be a string with incorrect quotes. Errors can have very different origins; I will point out the most common ones as they arise. You will likely encounter syntax errors often while learning to write Python code. These errors are the least specific type of failure, so they can be difficult and frustrating to identify and correct. If you get stuck with a particularly stubborn error, review the relevant section of this guide or check your quotes and syntax carefully.

Note: Your editor's syntax highlighting feature will help you detect some syntax errors quickly while writing your programs. If you see Python code highlighted as if it were English or Spanish highlighted as if it were Python code, there may be a wrong quote somewhere in your file.
