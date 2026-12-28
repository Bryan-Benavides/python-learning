# Chapter 3 Summary — Introducing Lists

## 1. Lists and indexing

A list stores an ordered, mutable collection of items in square brackets:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0])
print(bicycles[-1])
```

Output:

```
trek
specialized
```

- Indexing starts at `0`.
- Negative indexes count from the end: `-1` is the last item, `-2` the second to last.
- An indexed value behaves like any other value (for example, `bicycles[0].title()`).
- Lists are ordered and mutable.

## 2. Changing, adding, and removing elements

| Task | Syntax |
|------|--------|
| Replace an item | `items[0] = 'x'` |
| Add to the end | `items.append('x')` |
| Insert at an index | `items.insert(0, 'x')` |
| Delete by index | `del items[0]` |
| Remove and keep the last item | `value = items.pop()` |
| Remove and keep an item by index | `value = items.pop(0)` |
| Remove first matching value | `items.remove('x')` |

- `append()` adds one item at a time, so you can build a list from an empty list.
- `insert()` shifts following items to the right.
- `pop()` returns the removed value; `remove()` deletes only the first match.

## 3. Organizing a list

- `items.sort()` sorts permanently in ascending/alphabetical order.
- `items.sort(reverse=True)` sorts in descending order.
- `sorted(items)` returns a sorted copy and leaves the original unchanged.
- `items.reverse()` reverses the current order permanently.
- `len(items)` returns the number of items.

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(sorted(cars))
print(cars)
```

Output:

```
['audi', 'bmw', 'subaru', 'toyota']
['bmw', 'audi', 'toyota', 'subaru']
```

## 4. Avoiding index errors

Accessing an index that does not exist causes an `IndexError`:

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[4])
```

```
IndexError: list index out of range
```

A four-item list has valid indexes `0`–`3` (and `-1`–`-4`). Use `len()` and remember that indexing starts at `0`.

## Key takeaways

- Lists are ordered and mutable.
- Use `append()`, `insert()`, `del`, `pop()`, and `remove()` to modify lists.
- Use `sort()` for permanent sorting and `sorted()` for a temporary copy.
- Negative indexes access items from the end; `IndexError` means the index is out of range.
