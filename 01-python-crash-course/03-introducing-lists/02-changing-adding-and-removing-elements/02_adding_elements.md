# Adding Elements to a List

You may want to add a new item to a list for several reasons. Maybe you want new aliens to appear in a game, new data to appear in a visualization, or new users to register on a website you built. Python offers several ways to add new data to existing lists.

## Appending Elements to the End of a List

The simplest way to add a new item is to append it to the list. Appending adds the new element at the end. Using the same motorcycle list from the previous example, let's add `'ducati'` at the end:

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
motorcycles.append('ducati')
print(motorcycles)
```

The `append()` method adds `'ducati'` to the end of the list without affecting any of the other elements:

```
['honda', 'yamaha', 'suzuki']
['honda', 'yamaha', 'suzuki', 'ducati']
```

The `append()` method makes it easy to build lists dynamically. For example, you can start with an empty list and then add items using a series of `append()` calls. Starting with an empty list, let's add the items `'honda'`, `'yamaha'`, and `'suzuki'`:

```python
motorcycles = []
motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')
print(motorcycles)
```

The resulting list is exactly the same as the lists in the earlier examples:

```
['honda', 'yamaha', 'suzuki']
```

Building lists this way is very common because you often do not know what data your users will enter until the program runs. To give control to users, start by defining an empty list to hold the values they enter. Then append each new value they provide to the list you just created.

## Inserting Elements into a List

You can add a new item at any position in a list with the `insert()` method. To do so, specify the index of the new item and its value.

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
motorcycles.insert(0, 'ducati')
print(motorcycles)
```

In this example, we insert the value `'ducati'` at the beginning of the list. The `insert()` method makes room at position 0 and stores `'ducati'` there.

```
['ducati', 'honda', 'yamaha', 'suzuki']
```

This operation shifts every other value in the list one position to the right.
