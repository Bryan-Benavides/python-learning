# A Simple Example

The following example shows how an `if` statement lets a program treat one item differently from the rest. We loop through a list of car names and print each one in title case:

```python
cars = ['audi', 'bmw', 'subaru', 'toyota']
for car in cars:
    print(car.title())
```

Output:

```
Audi
Bmw
Subaru
Toyota
```

Suppose we want to print `'BMW'` in all uppercase because it is a special name. We can add an `if` statement inside the loop:

```python
cars = ['audi', 'bmw', 'subaru', 'toyota']
for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())
```

Output:

```
Audi
BMW
Subaru
Toyota
```

The `if` statement checks the condition `car == 'bmw'` for each item. When it is true, Python runs the indented line `print(car.upper())`; when it is false, Python runs the `else` block and prints the name in title case.
