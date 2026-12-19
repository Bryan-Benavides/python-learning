# Naming and Using Variables

When you use variables in Python, you must follow a set of rules and guidelines. Breaking some of these rules causes errors; other guidelines simply help you write code that is easier to read and understand. Keep these rules in mind when working with variables:

## Allowed characters
Variable names can only contain letters, numbers, and underscores. They can start with a letter or an underscore, but not with a number. For example, you can name a variable `message_1`, but not `1_message`.

## No spaces
Spaces are not allowed in variable names, but underscores can separate words. For example, `greeting_message` works, but `greeting message` causes an error.

## Avoid reserved words
Avoid using Python keywords and built-in function names as variable names. For example, do not use `print` as a variable name, because Python reserves it for a specific programming purpose (see the section "Python Keywords and Built-in Functions").

## Short but descriptive names
Variable names should be short but descriptive. For example, `name` is better than `n`, `student_name` is better than `s_n`, and `student_name` is better than `name_length_of_person`.

## Confusing characters
Be careful using the lowercase letter `l` and the uppercase letter `O`, because they can be confused with the numbers `1` and `0`.

It takes some practice to learn how to create good variable names, especially as your programs become more complex. As you write programs and start reading other people's code, you will get better at creating meaningful names.

Note: The Python variables we will use for now are lowercase. You will not get errors if you use uppercase, but uppercase letters in variable names have special meanings that we will cover in later chapters.
