# Integers and Floats Together

When you divide two numbers in Python, even if both are integers and the result is exact, you always get a float:

```python
4 / 2
```

Output:
```
2.0
```

If you mix an integer and a float in any operation, the result is also a float:

```python
1 + 2.0
```

Output:
```
3.0
```

```python
2 * 3.0
```

Output:
```
6.0
```

```python
3.0 ** 2
```

Output:
```
9.0
```

Python defaults to a float whenever an operation involves a float, even if the result is exact. This means that once a float enters the calculation, the output will always be a float.
