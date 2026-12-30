# Chapter 5 Summary — If Statements

## 1. Conditional tests

A conditional test is an expression that evaluates to `True` or `False`. Python runs the code after an `if` statement only when the test is `True`.

| Test | Meaning |
|------|---------|
| `a == b` | Equal |
| `a != b` | Not equal |
| `a < b`, `a <= b` | Less than, less than or equal to |
| `a > b`, `a >= b` | Greater than, greater than or equal to |
| `x in items` | Value appears in the list |
| `x not in items` | Value does not appear in the list |
| `cond1 and cond2` | Both conditions are true |
| `cond1 or cond2` | At least one condition is true |

- Equality is **case-sensitive**; `car.lower() == 'audi'` ignores case without changing `car`.
- `and` needs both conditions to be true; `or` needs at least one.
- Boolean values are `True` and `False` and can track program state.

```python
car = 'Audi'
print(car == 'audi')
print(car.lower() == 'audi')
```

Output:

```
False
True
```

## 2. if statements

- A simple `if` runs its block only when the test passes.
- `if-else` chooses one of two blocks.
- `if-elif-else` checks tests in order and runs only the first passing block.
- Multiple `elif` blocks can test more categories; `else` is optional.
- Omit `else` when you want the final condition to be explicit and tested.
- Use independent `if` statements, not `elif`, when more than one condition can be true.

```python
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission cost is ${price}.")
```

Output:

```
Your admission cost is $25.
```

## 3. Using if statements with lists

- Put an `if` inside a `for` loop to handle special items differently.
- An empty list evaluates to `False`; a non-empty list evaluates to `True`, so `if requested_toppings:` checks that it is not empty.
- Use `in` and `not in` with multiple lists to validate requests.

```python
available_toppings = ['mushrooms', 'olives', 'green peppers',
                      'pepperoni', 'pineapple', 'extra cheese']
requested_toppings = ['mushrooms', 'french fries', 'extra cheese']
for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")
print("\nFinished making your pizza!")
```

Output:

```
Adding mushrooms.
Sorry, we don't have french fries.
Adding extra cheese.

Finished making your pizza!
```

## 4. Styling if statements

- PEP 8 recommends a single space around comparison operators: `if age < 4:` instead of `if age<4:`.
- The space does not change how Python interprets the code; it improves readability.

## Quick reference

| Concept | Syntax |
|---------|--------|
| Equality / inequality | `a == b`, `a != b` |
| Numerical comparison | `a < b`, `a >= b` |
| Multiple conditions | `cond1 and cond2`, `cond1 or cond2` |
| Membership | `value in items`, `value not in items` |
| Simple `if` | `if test:` |
| Two-way choice | `if test: ... else: ...` |
| Multiple choices | `if test1: ... elif test2: ... else: ...` |
| Independent tests | repeated `if` statements |
| Styling | `if age < 4:` |
