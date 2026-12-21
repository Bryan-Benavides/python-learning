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
        ├── 01-variables/
        │   ├── 00-introduction-variables.md   # Subtopic intro
        │   ├── 01_naming_and_using_variables.md   # Theory (.md)
        │   ├── 01_naming_and_using_variables.py   # Documented code (.py)
        │   ├── 02_avoiding_name_errors.py         # Placeholder .py (empty until content added)
        │   └── 03_variables_are_labels.py         # Placeholder .py (empty until content added)
        └── 02-strings/                    # Strings subtopic (renamed from 02-cadenas/)
            ├── 00-introduction-strings.md
            ├── 01_change_case.md + .py
            ├── 02_variables_in_strings.md + .py
            ├── 03_tabs_newlines.md + .py
            ├── 04_remove_whitespace.md + .py
            ├── 05_remove_prefixes.md + .py
            └── 06_avoid_syntax_errors.md + .py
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
- `.py` files may be empty placeholders if content has not been provided yet. Do not leave a `.py` with incomplete code that breaks execution.
- Do not reference appendices, chapters, or sections from external books that do not exist in this repository. All internal references must point to files that exist in the repo. Replace mentions of "Appendix C" or similar with a direct instruction or a link to a local file.
- Before moving or restructuring large folders, show the proposed tree and confirm. Do not block or reject user-decided changes.
- If you rename a folder or file, update all references in `README.md` and `AGENTS.md` immediately.

## Workflow for adding a new chapter or subtopic

1. Create the chapter folder under `01-python-crash-course/` (e.g., `03-numbers/`).
2. Create `00-introduction.md` at chapter level with the chapter theory.
3. Create subtopic folders inside the chapter (e.g., `01-integers/`, `02-floats/`).
4. Inside each subtopic folder, create `00-introduction-<subtopic>.md` first (theory), then the `.py` files.
5. If the chapter has exercises, create an `exercises/` folder inside the chapter root (not inside subtopics).
6. Update the progress table in `README.md` with the new chapter row.
7. Mirror everything in Spanish to `python-learning-spanish` before considering the task complete.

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
- To verify a script works, run it and compare the terminal output against the `# Output:` comments in the file. If they differ, the file needs correction.

## Progress tracking

- `README.md` contains a progress table. When completing a chapter, update its row status to ✅ Completed and add links to notes/exercises.
- Do not pre-fill future chapters in the table.

## Spanish mirror (keep in sync)

- `python-learning` is the Git repository; docs in English.
- `python-learning-spanish` at `C:\dev\python-learning-spanish` is the exact Spanish copy without `.git`, `.gitignore`, or `README.md`.
- Every change to `python-learning` must be mirrored in Spanish: same structure, same file names, docs translated to Spanish.
- Always edit `python-learning` (English) first, then translate and mirror to `python-learning-spanish`. Never edit only the Spanish copy without reflecting the change in English.
- Folder structure must be identical between both repos. File names may differ in language, but the tree shape must match.
