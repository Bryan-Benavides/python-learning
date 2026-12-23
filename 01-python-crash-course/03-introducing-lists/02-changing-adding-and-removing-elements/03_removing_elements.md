# Removing Elements from a List

You will often need to remove one or more items from a list. For example, when a player shoots an alien, you need to remove it from the list of active aliens. Or if a user decides to cancel their account on a web application, you need to remove them from the list of active users. You can remove an item based on its position in the list or based on its value.

## Removing an Element with the `del` Statement

If you know the position of the item you want to remove from a list, you can use the `del` statement:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
del motorcycles[0]
print(motorcycles)
```

In this example we use `del` to remove the first item, `'honda'`, from the list of motorcycles:

```
['honda', 'yamaha', 'suzuki']
['yamaha', 'suzuki']
```

You can remove an element from any position in a list with `del` if you know its index. For example, to remove the second item, `'yamaha'`, from the list, you would do this:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
del motorcycles[1]
print(motorcycles)
```

The second motorcycle has been deleted:

```
['honda', 'yamaha', 'suzuki']
['honda', 'suzuki']
```

In both examples, once you use `del` you can no longer access the value that was removed from the list.

## Removing an Item with the `pop()` Method

Sometimes you need to use the value of an item after removing it from a list. For example, you might need the x and y position of an alien you just shot so you can draw an explosion at that position. On a web application, you might need to remove a user from the list of active members so you can add them to a list of inactive members.

The `pop()` method removes the last item from a list, but it lets you work with that item afterward. The term "pop" comes from English and refers to a stack of items where the top one is taken off. In this analogy, the top of the stack corresponds to the end of a list.

Let's pop a motorcycle from our list:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)
```

We start by defining and printing the list `motorcycles`. Next we pop a value from the list and store it in the variable `popped_motorcycle`. We print the list to see whether the value has been removed. Then we print the popped value to confirm that we still have access to it.

The output shows that the value `'suzuki'` has disappeared from the end of the list and has been assigned to `popped_motorcycle`:

```
['honda', 'yamaha', 'suzuki']
['honda', 'yamaha']
suzuki
```

What could be useful about `pop()`? Imagine that the motorcycles in the list are stored in chronological order by purchase date. In that case, we could use `pop()` to display a sentence about the last motorcycle we bought:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
last_owned = motorcycles.pop()
print(f"The last motorcycle I owned was a {last_owned.title()}.")
```

The output is a simple sentence about the most recent motorcycle we owned:

```
The last motorcycle I owned was a Suzuki.
```

## Popping Elements from Any Position in a List

You can use `pop()` to remove an element from any position in a list by including the index of that element inside the parentheses.

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
first_owned = motorcycles.pop(0)
print(f"The first motorcycle I owned was a {first_owned.title()}.")
```

We start by popping the first motorcycle from the list, and then we print a message about it. The output is a simple sentence describing our first motorcycle:

```
The first motorcycle I owned was a Honda.
```

Remember that when you use `pop()`, the item you work with is no longer stored in the list.

If you are not sure whether to use `del` or `pop()`, follow this rule of thumb: when you want to remove an item from a list and never use it again, use `del`; when you want to use an item after removing it from the list, use `pop()`.

## Removing an Item by Value

Sometimes you do not know the position of the value you need to remove from a list. If you only know the value of the item, you can use the `remove()` method.

For example, suppose we want to remove the value `'ducati'` from the list of motorcycles:

```python
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)
motorcycles.remove('ducati')
print(motorcycles)
```

The `remove()` method tells Python to figure out where `'ducati'` is in the list and delete that element:

```
['honda', 'yamaha', 'suzuki', 'ducati']
['honda', 'yamaha', 'suzuki']
```

You can also use `remove()` to work with a value that is being removed from a list. Let's remove the value `'ducati'` and print the reason we are removing it from the list:

```python
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)
too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f"\nA {too_expensive.title()} is too expensive for me.")
```

After defining the list, we assign the value `'ducati'` to the variable `too_expensive`. Then we use that variable to tell Python which value to remove from the list. The value `'ducati'` has been removed from the list, but we can still access it through the variable `too_expensive`, which lets us print a sentence explaining that we removed `'ducati'` from our list of motorcycles because it is too expensive:

```
['honda', 'yamaha', 'suzuki', 'ducati']
['honda', 'yamaha', 'suzuki']

A Ducati is too expensive for me.
```

Note: `remove()` deletes only the first occurrence of the value you specify. If the value might appear more than once in the list, you will need to use a loop to make sure all occurrences are removed. You will see how to do this later in the guide.
