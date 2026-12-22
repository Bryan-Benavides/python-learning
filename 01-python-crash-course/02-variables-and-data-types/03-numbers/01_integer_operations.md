# Integer Operations

Integers are whole numbers without a decimal point. Python makes it easy to work with them using the standard arithmetic symbols: plus (+) for addition, minus (-) for subtraction, asterisk (*) for multiplication, and forward slash (/) for division. When you type these expressions in a terminal session, Python evaluates them and shows the result right away.

```python
2 + 3
```
Output:
```
5
```

```python
3 - 2
```
Output:
```
1
```

```python
2 * 3
```
Output:
```
6
```

```python
3 / 2
```
Output:
```
1.5
```

Notice that division with `/` always produces a decimal result, even when the numbers divide evenly.

## Exponents with `**`

Python uses two asterisks (`**`) to represent exponents. This is how you raise a number to a power:

```python
3 ** 2
```

Output:
```
9
```

```python
3 ** 3
```

Output:
```
27
```

```python
10 ** 6
```

Output:
```
1000000
```

## Order of Operations

Python follows the standard mathematical order of operations: multiplication and division are performed before addition and subtraction. You can use parentheses to change the evaluation order and force Python to calculate the part inside the parentheses first.

```python
2 + 3*4
```

Output:
```
14
```

```python
(2 + 3) * 4
```

Output:
```
20
```

In the first example, Python multiplies 3 by 4 first, then adds 2, giving 14. In the second example, the parentheses force Python to add 2 and 3 first, then multiply by 4, giving 20.

The spacing around operators does not change how Python evaluates the expression, but it helps make the code easier to read when you scan it quickly.
