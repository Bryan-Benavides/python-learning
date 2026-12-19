# AGENTS.md

Personal Python study repository (log, guide, and exercise notebook). Based on *Python Crash Course* by Eric Matthes. Large projects or own systems go in separate repositories.

## Repository structure

```
python-learning/
├── LICENSE                              # MIT License
├── README.md                            # Introduction + progress table
├── AGENTS.md                            # This file
├── projects/                            # Own projects (separate from the book)
└── 01-python-crash-course/              # Book content by chapter
    ├── 01-getting-started/
    │   ├── 01-notes.md
    │   ├── 01_hello_world.py
    │   └── exercises/
    └── 02-variables-and-data-types/
        ├── 00-introduction.md           # Chapter intro (outside subtopic folders)
        └── 01-variables/
            ├── 00-introduction-variables.md   # Subtopic intro
            ├── 01_naming_and_using_variables.md   # Theory (.md)
            ├── 01_naming_and_using_variables.py   # Documented code (.py)
            ├── 02_avoiding_name_errors.py         # Placeholder .py (empty until content added)
            └── 03_variables_are_labels.py         # Placeholder .py (empty until content added)
```

## Mandatory naming conventions

- Folders (chapters, topics, subfolders): `kebab-case`, lowercase, no accents, no `ñ`, no spaces.
  - Examples: `01-python-crash-course`, `01-getting-started`, `02-variables-and-data-types`.
- `.py` files: `snake_case`, lowercase, numbered with two digits when order matters.
  - Examples: `01_hello_world.py`, `01_naming_and_using_variables.py`.
- `.md` files: `kebab-case` numbered with two digits (`01-notes.md`), except `README.md`, `.gitignore`, `AGENTS.md`, `LICENSE`.
- Chapter folders live under `01-python-crash-course/`. Chapter intro goes in `00-introduction.md` at chapter level. Subtopic intro goes in `00-introduction-<subtopic>.md` inside the subtopic folder. Each chapter also has an `exercises/` folder for challenge solutions.

## Content rules

- Use **only** chapters, topics, subtopics, concepts, and exercises the user provides. Do not invent syllabi or pre-fill future chapters.
- Relate folder and file names to the exact chapter/topic/subtopic indicated by the user.
- Intentional syntax-error code: leave commented or documented in `.md`, not in `.py`, so `.py` files don't break executions.
- Code comments: brief and clear in English (python-learning) or Spanish (python-learning-spanish).
- `.py` files may be empty placeholders if content has not been provided yet.
- Before moving or restructuring large folders, show the proposed tree and confirm. Do not block or reject user-decided changes.

## Pattern for long topics

- If a subtopic is long or complex, split it into two files with the same base name:
  - `NN_topic.md` — theory, explanation, concepts.
  - `NN_topic.py` — documented code with brief comments per line, ready to run.
- If a subtopic is short, a single `.py` with brief comments is enough.

## Console output comments in `.py` files

- Every `print()` statement in `.py` examples must be followed by a comment showing the exact console output.
  - Example: `print(message)   # Output: Hello Python world!`
- Examples must only use concepts already explained (variables, `print()`, basic syntax). No advanced topics.
- Examples can reuse the same code shown in the `.md` theory file, plus additional ones written by the assistant.

## Execution and environment

- Requirement: Python 3.x (tested with 3.15).
- Run a script: `python ruta/al/archivo.py` (or `python3` on macOS/Linux).
- Optional venv: `python -m venv venv` then activate (`.\venv\Scripts\activate` on Windows, `source venv/bin/activate` on macOS/Linux).
- `.gitignore` covers `__pycache__/`, venvs, and temporals. Do not add ignores without reason.
- No test suite, CI, linter, or formatter configured. Run scripts directly with `python`; do not assume `test`/`lint` commands.

## Progress tracking

- `README.md` contains a progress table. When completing a chapter, update its row status to ✅ Completed and add links to notes/exercises.
- Do not pre-fill future chapters in the table.

## Spanish mirror (keep in sync)

- `python-learning` is the Git repository; docs in English.
- `python-learning-spanish` at `C:\dev\python-learning-spanish` is the exact Spanish copy without `.git`, `.gitignore`, or `README.md`.
- Every change to `python-learning` must be mirrored in Spanish: same structure, same file names, docs translated to Spanish.
