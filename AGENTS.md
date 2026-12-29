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
    │   ├── 02-summary.md
    │   └── exercises/
    ├── 02-variables-and-data-types/
    │   ├── 00-introduction.md
    │   ├── 01-variables/
    │   │   ├── 00-introduction-variables.md
    │   │   ├── 01_naming_and_using_variables.md + .py
    │   │   ├── 02_avoiding_name_errors.md + .py
    │   │   ├── 03_variables_are_labels.md + .py
    │   │   └── exercises/
    │   ├── 02-strings/
    │   │   ├── 00-introduction-strings.md
    │   │   ├── 01_change_case.md + .py
    │   │   ├── 02_variables_in_strings.md + .py
    │   │   ├── 03_tabs_newlines.md + .py
    │   │   ├── 04_remove_whitespace.md + .py
    │   │   ├── 05_remove_prefixes.md + .py
    │   │   ├── 06_avoid_syntax_errors.md + .py
    │   │   └── exercises/
    │   ├── 03-numbers/
    │   │   ├── 00-introduction-numbers.md
    │   │   ├── 01_integer_operations.md + .py
    │   │   ├── 02_floats.md + .py
    │   │   ├── 03_integers_and_floats.md + .py
    │   │   ├── 04_underscores_in_numbers.md + .py
    │   │   ├── 05_multiple_assignment.md + .py
    │   │   ├── 06_constants.md + .py
    │   │   └── exercises/
    │   ├── 04-comments/
    │   │   ├── 00-introduction-comments.md
    │   │   ├── 01_how_to_write_comments.md + .py
    │   │   ├── 02_what_kind_of_comments.md + .py
    │   │   └── exercises/
    │   ├── 05-zen-of-python/
    │   │   ├── 00-introduction-zen-of-python.md
    │   │   └── 01_the_zen_of_python.py
    │   └── 06-summary.md
    ├── 03-introducing-lists/
        ├── 00-introduction.md
        ├── 01-what-is-a-list/
        │   ├── 00-introduction-what-is-a-list.md
        │   ├── 00_what_is_a_list.py
        │   ├── 01_accessing_elements.md + .py
        │   ├── 02_index_positions_start_at_0.md + .py
        │   ├── 03_using_individual_values.md + .py
        │   └── exercises/
        │       ├── 18_names.py
        │       ├── 19_greetings.py
        │       └── 20_your_own_list.py
        ├── 02-changing-adding-and-removing-elements/
        │   ├── 00-introduction-changing-adding-and-removing-elements.md
        │   ├── 01_modifying_elements.md + .py
        │   ├── 02_adding_elements.md + .py
        │   ├── 03_removing_elements.md + .py
        │   └── exercises/
        │       ├── 21_guest_list.py
        │       ├── 22_changing_guest_list.py
        │       ├── 23_more_guests.py
        │       └── 24_shrinking_guest_list.py
        ├── 03-organizing-a-list/
        │   ├── 00-introduction-organizing-a-list.md
        │   ├── 01_sorting_a_list_permanently.md + .py
        │   ├── 02_sorting_a_list_temporarily.md + .py
        │   ├── 03_printing_a_list_in_reverse_order.md + .py
        │   ├── 04_finding_the_length_of_a_list.md + .py
        │   └── exercises/
        │       ├── 25_seeing_the_world.py
        │       ├── 26_dinner_guests.py
        │       └── 27_every_function.py
        ├── 04-avoiding-index-errors/
        │   ├── 00-introduction-avoiding-index-errors.md
        │   ├── 00_avoiding_index_errors.py
        │   └── exercises/
        │       └── 28_intentional_error.py
        └── 05-summary.md
    ├── 04-working-with-lists/
        ├── 00-introduction.md
        ├── 01-looping-through-an-entire-list/
            ├── 00-introduction-looping-through-an-entire-list.md
            ├── 01_a_closer_look_at_looping.md + .py
            ├── 02_doing_more_work_within_a_for_loop.md + .py
            ├── 03_doing_something_after_a_for_loop.md + .py
        ├── 02-avoiding-indentation-errors/
            ├── 00-introduction-avoiding-indentation-errors.md
            ├── 01_forgetting_to_indent.md + .py
            ├── 02_forgetting_to_indent_additional_lines.md + .py
            ├── 03_indenting_unnecessarily.md + .py
            ├── 04_indenting_unnecessarily_after_the_loop.md + .py
            ├── 05_forgetting_the_colon.md + .py
            └── exercises/
                ├── 29_pizzas.py
                └── 30_animals.py
        ├── 03-making-numerical-lists/
            ├── 00-introduction-making-numerical-lists.md
            ├── 01_using_the_range_function.md + .py
            ├── 02_using_range_to_make_a_list_of_numbers.md + .py
            ├── 03_simple_statistics_with_a_list_of_numbers.md + .py
            ├── 04_list_comprehensions.md + .py
            └── exercises/
                ├── 31_counting_to_twenty.py
                ├── 32_one_million.py
                ├── 33_summing_a_million.py
                ├── 34_odd_numbers.py
                ├── 35_threes.py
                ├── 36_cubes.py
                └── 37_cube_comprehension.py
        ├── 04-working-with-part-of-a-list/
            ├── 00-introduction-working-with-part-of-a-list.md
            ├── 01_slicing_a_list.md + .py
            ├── 02_looping_through_a_slice.md + .py
            ├── 03_copying_a_list.md + .py
            └── exercises/
                ├── 38_slices.py
                ├── 39_my_pizzas_your_pizzas.py
                └── 40_more_loops.py
        ├── 05-tuples/
            ├── 00-introduction-tuples.md
            ├── 01_defining_a_tuple.md + .py
            ├── 02_looping_through_all_values_in_a_tuple.md + .py
            ├── 03_overwriting_a_tuple.md + .py
            └── exercises/
                ├── 41_buffet.py
                ├── 42_tuple_slices.py
                └── 43_tuple_statistics.py
        ├── 06-styling-your-code/
        │   ├── 00-introduction-styling-your-code.md
        │   ├── 01_the_style_guide.md + .py
        │   ├── 02_indentation.md + .py
        │   ├── 03_line_length.md + .py
        │   ├── 04_blank_lines.md + .py
        │   ├── 05_other_style_guidelines.md + .py
        │   └── exercises/
        │       ├── 44_pep_8.py
        │       └── 45_code_review.py
        └── 07-summary.md
    └── 05-if-statements/
        ├── 00-introduction.md
        ├── 01_a_simple_example.md + .py
        └── 01-conditional-tests/
            ├── 00-introduction-conditional-tests.md
            ├── 01_checking_for_equality.md + .py
            ├── 02_ignoring_case_when_checking_for_equality.md + .py
            ├── 03_checking_for_inequality.md + .py
            ├── 04_numerical_comparisons.md + .py
            ├── 05_checking_multiple_conditions.md + .py
            ├── 06_checking_whether_a_value_is_in_a_list.md + .py
            ├── 07_checking_whether_a_value_is_not_in_a_list.md + .py
            ├── 08_boolean_expressions.md + .py
            └── exercises/
                ├── 46_conditional_tests.py
                └── 47_more_conditional_tests.py
```

## Mandatory naming conventions

- Folders (chapters, topics, subfolders): `kebab-case`, lowercase, no accents, no `ñ`, no spaces.
  - Examples: `01-python-crash-course`, `01-getting-started`, `02-variables-and-data-types`.
- `.py` files: `snake_case`, lowercase, numbered with two digits when order matters.
  - Examples: `01_hello_world.py`, `01_naming_and_using_variables.py`.
- `.md` files: `kebab-case` numbered with two digits (`01-notes.md`), except `README.md`, `.gitignore`, `AGENTS.md`, `LICENSE`.
- Chapter folders live under `01-python-crash-course/`. Chapter intro goes in `00-introduction.md` at chapter level. Subtopic intro goes in `00-introduction-<subtopic>.md` inside the subtopic folder.
- Exercises live in an `exercises/` folder inside the corresponding topic folder (or at chapter root for a single-topic chapter such as `01-getting-started`).
- Chapter summaries live at the chapter root after the last subtopic: `NN-summary.md` (for example, `02-summary.md`, `06-summary.md`).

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

1. Create the chapter folder under `01-python-crash-course/` (e.g., `03-introducing-lists/`).
2. Create `00-introduction.md` at chapter level with the chapter theory.
3. Create subtopic folders inside the chapter (e.g., `01-what-is-a-list/`).
4. Inside each subtopic folder, create `00-introduction-<subtopic>.md` first (theory), then the `.py` files.
5. If a topic has exercises, create an `exercises/` folder inside the corresponding topic folder (or at chapter root for a single-topic chapter).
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
- `python-learning-spanish` at `C:\dev\python-learning-spanish` mirrors the repository content in Spanish (`README.md`, `AGENTS.md`, `LICENSE`, and chapter files), without `.git` or `.gitignore`.
- Every change to `python-learning` must be mirrored in Spanish: same structure, docs translated to Spanish.
- Always edit `python-learning` (English) first, then translate and mirror to `python-learning-spanish`. Never edit only the Spanish copy without reflecting the change in English.
- The folder tree must be identical between both repositories. File names may differ in language (translated in the Spanish repo), but the tree shape must match.
