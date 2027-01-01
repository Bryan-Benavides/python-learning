# A List in a Dictionary

Instead of putting a dictionary inside a list, sometimes it's useful to put a list inside a dictionary. For example, think about how you would describe a pizza that a customer has ordered. If we used only a list, all we could really store would be a list of the pizza's toppings. With a dictionary, the list of ingredients can be just one aspect of the pizza we're describing.

In the following example, we're going to store two kinds of information for each pizza: a crust type and the list of toppings. The latter is a value associated with the key `'toppings'`. To use the items in the list, we give the name of the dictionary and the key `'toppings'`, as we would with any dictionary value. Instead of retrieving a single value, we get a list of toppings:

```python
# Store information about a pizza being ordered.
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
}

# Summarize the order.
print(f"You ordered a {pizza['crust']}-crust pizza "
      "with the following toppings:")

for topping in pizza['toppings']:
    print(f"\t" + topping)
```

We start with a dictionary that holds information about a pizza that someone has ordered. One of the dictionary's keys is `'crust'` and its associated value is the string `'thick'`. The next key, `'toppings'`, has a list of all the requested ingredients as its value. We summarize the order before preparing the pizza. When you have to break a long line in a `print()` call, choose a suitable point to split the line to be printed and end the line with a quote. Indent the next line, add an opening quote, and continue the string. Python automatically combines all the strings it finds inside the parentheses. To print the ingredients, we write a `for` loop. To access the list of ingredients, we use the key `'toppings'` so Python extracts the ingredients from the dictionary.

The following output summarizes the pizza we plan to prepare:

```
You ordered a thick-crust pizza with the following toppings:
    mushrooms
    extra cheese
```

We can nest a list in a dictionary whenever we want to associate more than one value with a single key. In the favorite programming languages example, if we stored each person's responses in a list, respondents could choose more than one preferred language. When looping through the dictionary, the value associated with each person would be a list of languages instead of just one. Inside the dictionary's `for` loop, we use another `for` loop to go through the list of languages associated with each person:

```python
favorite_languages = {
    'jen': ['python', 'rust'],
    'sarah': ['c'],
    'edward': ['rust', 'go'],
    'phil': ['python', 'haskell'],
}

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")
```

The value associated with each name in `favorite_languages` is now a list. Notice that some people have only one favorite language while others have several. When we loop through the dictionary, we use the variable name `languages` to hold each dictionary value because we know each value will be a list. Inside the dictionary's main loop, we use another `for` loop to go through each person's list of favorite languages. Now each person can mention as many languages as they want:

```

Jen's favorite languages are:
    Python
    Rust

Sarah's favorite languages are:
    C

Edward's favorite languages are:
    Rust
    Go

Phil's favorite languages are:
    Python
    Haskell
```

To refine this program, we could include an `if` statement at the beginning of the dictionary's `for` loop to see whether each person has more than one favorite language by examining the value of `len(languages)`. If someone has more than one language, the output should be the same; on the other hand, if they have only one, we could change the wording to reflect that. For example, we could say "Sarah's favorite language is C," using the singular.

> **Note:** It's not recommended to nest too many lists and dictionaries. If you nest items many more levels than in the previous examples, or work with someone else's code that has many levels of nesting, there's a fairly good chance there's a simpler way to solve the problem.
