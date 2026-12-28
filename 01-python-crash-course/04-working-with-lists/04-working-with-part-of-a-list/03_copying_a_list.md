# Copying a List

Often, you will want to start with an existing list and make an entirely new list based on the first one. Let's see how to do that by copying a list. We'll look at a situation where copying a list is useful.

To copy a list, you can make a slice that includes the entire original list by omitting both the first index and the second index (`[:]`). This tells Python to make a slice that starts at the first element and ends at the last element, creating a copy of the entire list.

For example, imagine we have a list of our favorite foods and we want to make another list of the foods a friend likes. This friend likes everything on our list, so we can create their list by copying ours:

```python
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)
```

First, we make a list of the foods we like and call it `my_foods`. Next, we create a new list called `friend_foods`. We make a copy of `my_foods` by requesting a slice of `my_foods` without specifying any indexes and store that copy in `friend_foods`. When we print each list, we see that both contain the same foods:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake']
```

To check that we really have two separate lists, we'll add a new food to each list and verify that each list keeps track of the right person's favorite foods:

```python
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)
```

We copy the original elements of `my_foods` into the new list `friend_foods`, just as in the previous example. Then we add a new food to each list: we add `'cannoli'` to `my_foods` and we add `'ice cream'` to `friend_foods`. Finally, we print both lists to see:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake', 'ice cream']
```

The output shows that `'cannoli'` now appears in our list of favorite foods, but not in our friend's list. We see that `'ice cream'` now appears in our friend's list, but not in ours.

If we had simply set `friend_foods` equal to `my_foods`, we would not produce two separate lists. For example, this is what happens when you try to copy a list without using a slice:

```python
my_foods = ['pizza', 'falafel', 'carrot cake']
# This doesn't work:
friend_foods = my_foods

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)
```

Instead of assigning a copy of `my_foods` to `friend_foods`, we set `friend_foods` equal to `my_foods`. This syntax tells Python to associate the new variable `friend_foods` with the list that is already associated with `my_foods`, so now both variables point to the same list. As a result, when we add `'cannoli'` to `my_foods`, it also appears in `friend_foods`. Similarly, `'ice cream'` appears in both lists, even though it seems like we only added it to `friend_foods`.

The output shows that both lists are the same now, which is not what we wanted:

```
My favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']

My friend's favorite foods are:
['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']
```

> **Note:** For now, don't worry about the details of this example. If you are trying to work with a copy of a list and you see unexpected behavior, make sure you copy the list using a slice as we did in the first example.
