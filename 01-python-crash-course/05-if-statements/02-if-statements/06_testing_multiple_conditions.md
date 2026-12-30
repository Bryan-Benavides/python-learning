# Testing Multiple Conditions

The `if-elif-else` chain is powerful, but it is only appropriate when we need to pass a single test. As soon as Python finds a test that passes, it skips the rest of the tests. This behavior is beneficial because it is efficient and lets us test one specific condition.

However, sometimes it is important to check all the conditions of interest. In those cases, we should use a series of simple `if` statements without `elif` or `else` blocks. This technique makes sense when more than one condition can be true and we want to act on all the conditions that evaluate to `True`.

Returning to the pizza example, if someone orders a pizza with two toppings, we should make sure to include both:

```python
requested_toppings = ['mushrooms', 'extra cheese']

if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")

print("\nFinished making your pizza!")
```

Output:

```
Adding mushrooms.
Adding extra cheese.

Finished making your pizza!
```

We start with a list of requested toppings. The first `if` statement checks whether the customer requested mushrooms on their pizza. If so, a message confirms that topping. The pepperoni check is another `if` statement, not an `elif` or `else` statement, so that test runs whether or not the first test passed. The last `if` statement checks whether the customer wants extra cheese, regardless of the results of the first two tests. All three independent tests are completed every time the program runs.

Because all the conditions in the example were evaluated, mushrooms and extra cheese are added to the pizza:

```
Adding mushrooms.
Adding extra cheese.

Finished making your pizza!
```

This code would not work well if we used an `if-elif-else` block, because the code would stop as soon as one test passed. This is what it would look like:

```python
requested_toppings = ['mushrooms', 'extra cheese']

if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
elif 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
elif 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")

print("\nFinished making your pizza!")
```

The test for `'mushrooms'` is the first one that passes, so mushrooms are added to the pizza. However, `'extra cheese'` and `'pepperoni'` are never checked because Python does not run any tests after the first passing test in an `if-elif-else` chain. The first topping requested by the customer is added to the pizza, but any others are missed:

```
Adding mushrooms.

Finished making your pizza!
```

In summary, if you want only one block of code to run, use an `if-elif-else` chain. If you need to run more than one block of code, use a series of independent `if` statements.
