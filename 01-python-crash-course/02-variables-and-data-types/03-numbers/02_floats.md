# Floats

In Python, a "float" is any number that includes a decimal point. This term is used in most programming languages and refers to the fact that the decimal point can appear anywhere within a number.

Every programming language must be carefully designed to handle decimal numbers correctly so that numbers behave as expected, no matter where the decimal appears.

In general, you can use decimals without worrying about their behavior. Just type the numbers you want to use, and Python will do what you expect:

```python
0.1 + 0.1
```
Output:

```
0.2
```

```python
0.2 + 0.2
```

Output:

```
0.4
```

```python
2 * 0.1
```
Output:

```
0.2
```

```python
2 * 0.2
```
Output:

```
0.4
```

However, keep in mind that sometimes you may get an arbitrary number of decimal places in the answer:

```python
0.2 + 0.1
```
Output:

```
0.30000000000000004
```

```python
3 * 0.1
```
Output:

```
0.30000000000000004
```

This happens in all programming languages and is nothing to worry about. Python tries to represent the result with as much precision as possible, which is sometimes difficult given how computers store numbers internally. For now, ignore the extra decimals; you will learn how to handle them when you need to in the projects covered later in this guide.
