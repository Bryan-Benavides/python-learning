# Python Learning — Personal Study Guide

![Python 3.15](https://img.shields.io/badge/Python-3.15-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Status: Learning](https://img.shields.io/badge/Status-Learning-orange)
![Book: Python Crash Course](https://img.shields.io/badge/Book-Python%20Crash%20Course-purple)

## About me

I'm Bryan Benavides, a systems engineering student and absolute beginner in programming. This repository is my personal study guide for learning Python from scratch.

## Objective and goals of this guide

This guide was created by me, Bryan Benavides, based on my reading and study of the book **Python Crash Course** (3rd edition) by Eric Matthes, known in Spanish as *Curso Intensivo de Python*. My goal is not only to read theory but to write code, practice every concept, and document my progress so that:

- **Anyone can read this guide and learn Python too.** The explanations are written to be didactic and accessible, even if you have never programmed before.
- **You have ready-to-use resources.** Every chapter includes notes, code examples, and solved exercises that you can copy, run, and modify on your own computer.
- **I build deep, polished Python skills.** I aim to master Python completely — not just the syntax, but the problem-solving mindset — so I can apply it to systems engineering and anything else I set my mind to.
- **I create a public record of my growth.** This repository shows my journey from zero to competent programmer, chapter by chapter, exercise by exercise.

This is not a copy-paste of the book. It is my own interpretation, rewritten in my own words, with my own code, my own mistakes, and my own reflections.

## About the book

This guide follows the structure and teachings of **Python Crash Course** by Eric Matthes. I take the majority of the concepts from the book because I am learning Python from zero, but I rewrite everything in my own voice and add my personal practice and notes.

## Progress table

| Chapter | Status | Notes | Exercises |
|---------|--------|-------|-----------|
| 01 — Getting Started | ✅ Completed | [View notes](./01-python-crash-course/01-getting-started/01-notes.md) · [Summary](./01-python-crash-course/01-getting-started/02-summary.md) | [View exercises](./01-python-crash-course/01-getting-started/exercises/) |
| 02 — Variables and Data Types | ✅ Completed | [View notes](./01-python-crash-course/02-variables-and-data-types/00-introduction.md) · [Summary](./01-python-crash-course/02-variables-and-data-types/06-summary.md) | [Variables](./01-python-crash-course/02-variables-and-data-types/01-variables/exercises/) · [Strings](./01-python-crash-course/02-variables-and-data-types/02-strings/exercises/) · [Numbers](./01-python-crash-course/02-variables-and-data-types/03-numbers/exercises/) · [Comments](./01-python-crash-course/02-variables-and-data-types/04-comments/exercises/) |
| 03 — Introducing Lists | ✅ Completed | [View notes](./01-python-crash-course/03-introducing-lists/00-introduction.md) · [Summary](./01-python-crash-course/03-introducing-lists/05-summary.md) | [What Is a List](./01-python-crash-course/03-introducing-lists/01-what-is-a-list/exercises/) · [Changing, Adding, and Removing Elements](./01-python-crash-course/03-introducing-lists/02-changing-adding-and-removing-elements/exercises/) · [Organizing a List](./01-python-crash-course/03-introducing-lists/03-organizing-a-list/exercises/) · [Avoiding Index Errors](./01-python-crash-course/03-introducing-lists/04-avoiding-index-errors/exercises/) |
| 04 — Working with Lists | ✅ Completed | [View notes](./01-python-crash-course/04-working-with-lists/00-introduction.md) · [Summary](./01-python-crash-course/04-working-with-lists/07-summary.md) | [Avoiding Indentation Errors](./01-python-crash-course/04-working-with-lists/02-avoiding-indentation-errors/exercises/) · [Making Numerical Lists](./01-python-crash-course/04-working-with-lists/03-making-numerical-lists/exercises/) · [Working with Part of a List](./01-python-crash-course/04-working-with-lists/04-working-with-part-of-a-list/exercises/) · [Tuples](./01-python-crash-course/04-working-with-lists/05-tuples/exercises/) · [Styling Your Code](./01-python-crash-course/04-working-with-lists/06-styling-your-code/exercises/) |
| 05 — If Statements | ✅ Completed | [View notes](./01-python-crash-course/05-if-statements/00-introduction.md) · [Summary](./01-python-crash-course/05-if-statements/05-summary.md) | [Conditional Tests](./01-python-crash-course/05-if-statements/01-conditional-tests/exercises/) · [If Statements](./01-python-crash-course/05-if-statements/02-if-statements/exercises/) · [Using if Statements with Lists](./01-python-crash-course/05-if-statements/03-using-if-statements-with-lists/exercises/) · [Styling if Statements](./01-python-crash-course/05-if-statements/04-styling-if-statements/exercises/) |
| 06 — Dictionaries | 🚧 In Progress | [View notes](./01-python-crash-course/06-dictionaries/00-introduction.md) | [Working with Dictionaries](./01-python-crash-course/06-dictionaries/01-working-with-dictionaries/exercises/) · [Looping Through a Dictionary](./01-python-crash-course/06-dictionaries/02-looping-through-a-dictionary/exercises/) · [Nesting](./01-python-crash-course/06-dictionaries/03-nesting/exercises/) |

> The table is updated as I complete each chapter.

## Repository structure

```
python-learning/
├── LICENSE                              # MIT License
├── README.md                            # This file — introduction and progress
├── AGENTS.md                            # Instructions for future sessions
├── 01-python-crash-course/              # Content based on Eric Matthes' book
│   ├── 01-getting-started/
│   │   ├── 01-notes.md
│   │   ├── 01_hello_world.py
│   │   ├── 02-summary.md
│   │   └── exercises/                   # My solutions to book challenges
│   ├── 02-variables-and-data-types/
│   │   ├── 00-introduction.md
│   │   ├── 01-variables/                # intro + theory .md + code .py + exercises/
│   │   ├── 02-strings/
│   │   ├── 03-numbers/
│   │   ├── 04-comments/
│   │   ├── 05-zen-of-python/
│   │   └── 06-summary.md
│   ├── 03-introducing-lists/
│   │   ├── 00-introduction.md
│   │   ├── 01-what-is-a-list/            # intro + theory .md + code .py + exercises/
│   │   ├── 02-changing-adding-and-removing-elements/
│   │   ├── 03-organizing-a-list/
│   │   ├── 04-avoiding-index-errors/
│   │   └── 05-summary.md
│   ├── 04-working-with-lists/
│   │   ├── 00-introduction.md
│   │   ├── 01-looping-through-an-entire-list/ # intro + theory .md + code .py
│   │   ├── 02-avoiding-indentation-errors/ # intro + theory .md + code .py + exercises/
│   │   ├── 03-making-numerical-lists/ # intro + theory .md + code .py + exercises/
│   │   ├── 04-working-with-part-of-a-list/ # intro + theory .md + code .py + exercises/
│   │   ├── 05-tuples/                   # intro + theory .md + code .py + exercises/
│   │   ├── 06-styling-your-code/        # intro + theory .md + code .py + exercises/
│   │   └── 07-summary.md
│   ├── 05-if-statements/
│   │   ├── 00-introduction.md
│   │   ├── 01_a_simple_example.md + .py
│   │   ├── 01-conditional-tests/        # intro + theory .md + code .py + exercises/
│   │   ├── 02-if-statements/            # intro + theory .md + code .py + exercises/
│   │   ├── 03-using-if-statements-with-lists/ # intro + theory .md + code .py + exercises/
│   │   ├── 04-styling-if-statements/    # intro + theory .md + exercises/
│   │   └── 05-summary.md
│   └── 06-dictionaries/
│       ├── 00-introduction.md
│       ├── 01_a_simple_dictionary.md + .py
│       ├── 01-working-with-dictionaries/ # intro + theory .md + code .py + exercises/
│       ├── 02-looping-through-a-dictionary/ # intro + theory .md + code .py + exercises/
│       └── 03-nesting/                  # intro + theory .md + code .py + exercises/
├── projects/                            # My own projects (separate from the book)
│   └── README.md
```

## How to use this repository

### Requirements
- Python 3.x (tested with Python 3.15)

### Run a script
```bash
python ruta/al/archivo.py
```

### Navigate chapters
Each chapter folder under `01-python-crash-course/` contains:
- `00-introduction.md` — Chapter introduction
- Topic folders (e.g., `01-variables/`, `02-strings/`) with their own intro, theory `.md`, documented `.py`, and `exercises/` folder
- Chapter 1 uses a single-topic layout: `01-notes.md`, `01_hello_world.py`, and `exercises/`
- A chapter summary is placed at the end of each chapter folder (e.g., `02-summary.md`, `06-summary.md`, `05-summary.md`, `07-summary.md`)

## License

This project is under the [MIT License](./LICENSE).
