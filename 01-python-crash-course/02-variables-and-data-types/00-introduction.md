# Chapter 2: Variables and Simple Data Types

In this chapter you will get to know the different data types you can work with in your Python programs. You will also learn how to use variables to represent data in a program.

## What really happens when we run hello_world.py

Let’s take a look at what Python does when we run `hello_world.py`. It turns out Python does quite a bit of work, even when running a simple program:

```python
print("Hello Python world!")
```

When you run this code, you get the following output:

```
Hello Python world!
```

When we run the `hello_world.py` file, the `.py` extension tells the system it is a Python program. The editor then runs the file through the Python interpreter, which reads the program and figures out what each word means. For example, when it sees the word `print` followed by parentheses, it prints (that is, displays) on screen whatever is inside the parentheses.

When we write programs, the editor highlights different parts of the program in different ways. For example, it recognizes that `print()` is the name of a function and shows that word in one color. It recognizes that `"Hello Python world!"` is not Python code and displays that phrase in a different color. This feature is known as “syntax highlighting” and it will be very useful when you start writing your own programs.
