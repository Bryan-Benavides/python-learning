# Using Individual Values from a List

You can use individual values from a list just as you would use any other variable. For example, you can use f-strings to create a message based on a value from a list.

Let's take the first bicycle from the list and compose a message using that value:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message = f"My first bicycle was a {bicycles[0].title()}."
print(message)
```

We create a sentence using the value of `bicycles[0]` and assign it to the variable `message`. The output is a simple sentence about the first bicycle in the list:

```
My first bicycle was a Trek.
```
