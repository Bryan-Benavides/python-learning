# Variables

Let’s try using a variable in `hello_world.py`. Add a line at the beginning of the file and modify the second line:

```python
message = "Hello Python world!"
print(message)
```

Run the program to see what happens. You should see the same output as before:

```
Hello Python world!
```

We have added a variable called `message`. All variables are connected to a value, which is the information associated with them. In this case, the value is the text `"Hello Python world!"`.

Adding a variable gives the Python interpreter a bit more work to do. When it processes the first line, it associates the variable `message` with the text `"Hello Python world!"`. When it reaches the second line, it prints the value associated with `message` on the screen.

Let’s expand this program by modifying `hello_world.py` to print a second message. Add a blank line to `hello_world.py` and then write these two lines of code:

```python
message = "Hello Python world!"
print(message)

message = "Hello Python Crash Course world!"
print(message)
```

Now, when you run `hello_world.py`, you should see an output with two lines:

```
Hello Python world!
Hello Python Crash Course world!
```

You can change the value of a variable in your program at any time, and Python always keeps track of its current value.
