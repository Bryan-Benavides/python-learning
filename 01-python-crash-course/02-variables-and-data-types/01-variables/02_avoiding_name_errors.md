# Avoiding Name Errors

Every programmer makes mistakes — every day. Good programmers also make mistakes, but they know how to respond effectively. In this section we will look at an error you will probably make soon and learn how to fix it.

## Writing code that causes an error on purpose

Let’s write code that generates an error on purpose. Notice the misspelled word `mesage`:

```python
message = "Hello Python Crash Course reader!"
print(mesage)
```

When an error occurs in a program, the Python interpreter tries hard to figure out where the problem is and provides a traceback when a program cannot run correctly. A traceback is a record that indicates where the interpreter found problems while trying to execute the code.

Here is an example of the traceback Python gives when we accidentally misspell a variable name:

```
Traceback (most recent call last):
  File "hello_world.py", line 2, in <module>
    print(mesage)
              ^^^^^
NameError: name 'mesage' is not defined. Did you mean: 'message'?
```

The output indicates that an error occurred on line 2 of the file `hello_world.py`. The interpreter shows the line to help us detect the error quickly and tells us the type of error found. In this case, it is a name error and informs us that the variable we want to print, `mesage`, has not been defined. Python cannot identify the supplied variable name. When there is a name error, it may be that we forgot to assign a value to the variable before using it, or that we misspelled the variable name. If Python finds a variable name similar to the unrecognized one, it will ask if that is the name you want to use.

In this example, we omitted the letter "s" in the variable name on the second line. The Python interpreter does not check the spelling of our code, but it does make sure that variable names are written correctly. Let’s see what happens if, for example, we misspell `message` on the line that defines the variable:

```python
mesage = "Hello Python Crash Course reader!"
print(mesage)
```

In this case, the program works:

```
Hello Python Crash Course reader!
```

The variable names match, so Python sees no problem. Programming languages are strict, but they do not take spelling into account. Therefore, you do not need to consider English or Spanish spelling and grammar rules when testing variable names and writing code.

Many programming errors are simply a one-character typo on a line of the program. If you spend a lot of time looking for this type of error, know that you are not alone. Many experienced and talented programmers spend hours locating these tiny errors. Take it with humor and keep going, aware that this is something that will happen frequently in your life as a programmer.
