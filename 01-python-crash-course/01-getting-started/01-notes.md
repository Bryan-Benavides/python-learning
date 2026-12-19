# 01 — Hello World: Your First Python Program

## Why this chapter exists

This is where I went from "I've never coded" to "I just ran my first Python program." The goal is simple: install Python, set up a code editor, write `hello_world.py`, and see it print something on your screen. Everything else in this guide builds on this moment.

## Step 1: Check if Python is already installed

Open your terminal and type:

```bash
python --version
```

On macOS or Linux, you might need `python3` instead.

If you see something like `Python 3.15.x`, you're good. If you get an error saying the command isn't recognized, you need to install Python.

**My setup:** I'm using Python 3.15. All examples in this guide work with Python 3.9 or later.

## Step 2: Install Python (if you don't have it)

Go to [python.org](https://python.org/) and download the latest installer for your operating system.

**Windows:** When running the installer, check the box that says **`Add Python.exe to PATH`**. This is the one step that saves you from headaches later. Avoid the Microsoft Store version; use the official installer from python.org.

**macOS:** Download the macOS installer from python.org. After installing, double-click `Install Certificates.command` so Python can find security certificates for libraries you'll install later.

**Linux:** Python is usually already installed. Open a terminal and type `python3` to check the version. If it's older than 3.9, follow the instructions at python.org to upgrade.

## Step 3: Install VS Code and the Python extension

I use [VS Code](https://code.visualstudio.com/) because it's free, works on every operating system, and highlights Python code as you write — which makes spotting mistakes much easier.

After installing VS Code:

1. Open VS Code.
2. Click the Extensions icon (the square blocks on the left sidebar).
3. Search for **Python** by Microsoft and click Install.
4. If a pop-up asks about additional tools, let it install them.

## Step 4: Write and run your first program

Create a folder on your desktop called `python_work`. Inside VS Code, create a new file, save it as `hello_world.py` in that folder, and type:

```python
print("Hello Python world!")
```

Run it with **Run > Run Without Debugging** or press **Ctrl+F5**. You should see:

```
Hello Python world!
```

If you see that output, congratulations — you just ran your first Python program.

## The file `01_hello_world.py` is in this folder

The script `01_hello_world.py` lives right here in `01-getting-started/`. You can open it, read the single line of code, and run it yourself to see the output. It's the same program shown above, saved as a file so you can experiment with it.

Try changing the text inside the quotes and running it again to see what happens.

## What this proves

A program this small has a real purpose: if it works on your system, any Python program you write should work too. Your environment is set up correctly.

## Running code without saving a file (the REPL)

You don't always need to create a file. Open your terminal and type:

```bash
python
```

(or `python3` on macOS/Linux). You'll see `>>>`, the Python prompt. Type:

```python
>>> print("Hello Python interpreter!")
Hello Python interpreter!
```

Type `exit()` or press Ctrl+D to leave. This is perfect for testing quick ideas.

## Running from the terminal (not just VS Code)

Most of the time you'll run code from VS Code, but sometimes you'll want to run a file directly from the terminal.

Navigate to your folder:

```bash
# Windows
cd Desktop\python_work
python hello_world.py

# macOS / Linux
cd Desktop/python_work/
python3 hello_world.py
```

## If something goes wrong

- **Read the error message from bottom to top.** Python's traceback usually points to the exact line.
- **Check quotes and parentheses.** `print("Hello")` works. `Print("Hello")` or `print("Hello)` will fail.
- **Take a break.** If you're stuck, step away for five minutes, delete the file, and write it again from scratch.
- **Ask for help.** The Python community is beginner-friendly. Explain what you tried, what happened, and someone will likely help.

## My exercises for this chapter

I solved the chapter challenges in the `exercises/` folder:

- `01_explore_python_org.md` — What I found on python.org
- `02_hello_world_typos.py` — Breaking the code on purpose to see what errors look like
- `03_infinite_skills.md` — Three programs I'd like to build someday

## Summary

In this chapter I installed Python 3.15, set up VS Code with the Python extension, wrote and ran `hello_world.py`, and learned how to use the terminal interpreter. In the next chapter I'll cover variables and data types.
