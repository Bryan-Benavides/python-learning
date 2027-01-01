# AGENTS.md

Personal Python study repository (log, guide, and exercise notebook). Based on *Python Crash Course* by Eric Matthes. Large projects or own systems go in separate repositories.

## Local error log

Read `AGENT_ERRORS.md` at the repository root before editing if it exists. It is gitignored and documents past agent mistakes and the rules to avoid repeating them.

## Repository structure

```
python-learning/
├── .gitignore
├── LICENSE                              # MIT License
├── README.md                            # Introduction + progress table
├── AGENTS.md                            # This file
├── projects/                            # Own projects (separate from the book)
│   └── README.md
└── 01-python-crash-course/              # Book content by chapter
    ├── 01-getting-started/
    │   ├── 01-notes.md
    │   ├── 01_hello_world.py
    │   ├── 02-summary.md
    │   └── exercises/
    │       ├── 01_explore_python_org.md
    │       ├── 02_hello_world_typos.py
    │       └── 03_infinite_skills.md
    ├── 02-variables-and-data-types/
    │   ├── 00-introduction.md
    │   ├── 01-variables/
    │   │   ├── 00-introduction-variables.md
    │   │   ├── 01_naming_and_using_variables.md + .py
    │   │   ├── 02_avoiding_name_errors.md + .py
    │   │   ├── 03_variables_are_labels.md + .py
    │   │   └── exercises/
    │   │       ├── 01_simple_message.py
    │   │       └── 02_simple_messages.py
    │   ├── 02-strings/
    │   │   ├── 00-introduction-strings.md
    │   │   ├── 01_change_case.md + .py
    │   │   ├── 02_variables_in_strings.md + .py
    │   │   ├── 03_tabs_newlines.md + .py
    │   │   ├── 04_remove_whitespace.md + .py
    │   │   ├── 05_remove_prefixes.md + .py
    │   │   ├── 06_avoid_syntax_errors.md + .py
    │   │   └── exercises/
    │   │       ├── 03_personal_message.py
    │   │       ├── 04_name_cases.py
    │   │       ├── 05_famous_quote.py
    │   │       ├── 06_famous_quote_2.py
    │   │       ├── 07_strip_names.py
    │   │       └── 08_remove_suffix.py
    │   ├── 03-numbers/
    │   │   ├── 00-introduction-numbers.md
    │   │   ├── 01_integer_operations.md + .py
    │   │   ├── 02_floats.md + .py
    │   │   ├── 03_integers_and_floats.md + .py
    │   │   ├── 04_underscores_in_numbers.md + .py
    │   │   ├── 05_multiple_assignment.md + .py
    │   │   ├── 06_constants.md + .py
    │   │   └── exercises/
    │   │       ├── 09_number_eight.py
    │   │       ├── 10_favorite_number.py
    │   │       ├── 11_large_number.py
    │   │       ├── 12_mixed_numbers.py
    │   │       ├── 13_multiple_assignment.py
    │   │       └── 14_constants.py
    │   ├── 04-comments/
    │   │   ├── 00-introduction-comments.md
    │   │   ├── 01_how_to_write_comments.md + .py
    │   │   ├── 02_what_kind_of_comments.md + .py
    │   │   └── exercises/
    │   │       ├── 15_add_comments.py
    │   │       └── 16_average_with_comments.py
    │   ├── 05-zen-of-python/
    │   │   ├── 00-introduction-zen-of-python.md
    │   │   └── 01_the_zen_of_python.py
    │   └── 06-summary.md
    ├── 03-introducing-lists/
    │   ├── 00-introduction.md
    │   ├── 01-what-is-a-list/
    │   │   ├── 00-introduction-what-is-a-list.md
    │   │   ├── 00_what_is_a_list.py
    │   │   ├── 01_accessing_elements.md + .py
    │   │   ├── 02_index_positions_start_at_0.md + .py
    │   │   ├── 03_using_individual_values.md + .py
    │   │   └── exercises/
    │   │       ├── 18_names.py
    │   │       ├── 19_greetings.py
    │   │       └── 20_your_own_list.py
    │   ├── 02-changing-adding-and-removing-elements/
    │   │   ├── 00-introduction-changing-adding-and-removing-elements.md
    │   │   ├── 01_modifying_elements.md + .py
    │   │   ├── 02_adding_elements.md + .py
    │   │   ├── 03_removing_elements.md + .py
    │   │   └── exercises/
    │   │       ├── 21_guest_list.py
    │   │       ├── 22_changing_guest_list.py
    │   │       ├── 23_more_guests.py
    │   │       └── 24_shrinking_guest_list.py
    │   ├── 03-organizing-a-list/
    │   │   ├── 00-introduction-organizing-a-list.md
    │   │   ├── 01_sorting_a_list_permanently.md + .py
    │   │   ├── 02_sorting_a_list_temporarily.md + .py
    │   │   ├── 03_printing_a_list_in_reverse_order.md + .py
    │   │   ├── 04_finding_the_length_of_a_list.md + .py
    │   │   └── exercises/
    │   │       ├── 25_seeing_the_world.py
    │   │       ├── 26_dinner_guests.py
    │   │       └── 27_every_function.py
    │   ├── 04-avoiding-index-errors/
    │   │   ├── 00-introduction-avoiding-index-errors.md
    │   │   ├── 00_avoiding_index_errors.py
    │   │   └── exercises/
    │   │       └── 28_intentional_error.py
    │   └── 05-summary.md
    ├── 04-working-with-lists/
    │   ├── 00-introduction.md
    │   ├── 01-looping-through-an-entire-list/
    │   │   ├── 00-introduction-looping-through-an-entire-list.md
    │   │   ├── 01_a_closer_look_at_looping.md + .py
    │   │   ├── 02_doing_more_work_within_a_for_loop.md + .py
    │   │   └── 03_doing_something_after_a_for_loop.md + .py
    │   ├── 02-avoiding-indentation-errors/
    │   │   ├── 00-introduction-avoiding-indentation-errors.md
    │   │   ├── 01_forgetting_to_indent.md + .py
    │   │   ├── 02_forgetting_to_indent_additional_lines.md + .py
    │   │   ├── 03_indenting_unnecessarily.md + .py
    │   │   ├── 04_indenting_unnecessarily_after_the_loop.md + .py
    │   │   ├── 05_forgetting_the_colon.md + .py
    │   │   └── exercises/
    │   │       ├── 29_pizzas.py
    │   │       └── 30_animals.py
    │   ├── 03-making-numerical-lists/
    │   │   ├── 00-introduction-making-numerical-lists.md
    │   │   ├── 01_using_the_range_function.md + .py
    │   │   ├── 02_using_range_to_make_a_list_of_numbers.md + .py
    │   │   ├── 03_simple_statistics_with_a_list_of_numbers.md + .py
    │   │   ├── 04_list_comprehensions.md + .py
    │   │   └── exercises/
    │   │       ├── 31_counting_to_twenty.py
    │   │       ├── 32_one_million.py
    │   │       ├── 33_summing_a_million.py
    │   │       ├── 34_odd_numbers.py
    │   │       ├── 35_threes.py
    │   │       ├── 36_cubes.py
    │   │       └── 37_cube_comprehension.py
    │   ├── 04-working-with-part-of-a-list/
    │   │   ├── 00-introduction-working-with-part-of-a-list.md
    │   │   ├── 01_slicing_a_list.md + .py
    │   │   ├── 02_looping_through_a_slice.md + .py
    │   │   ├── 03_copying_a_list.md + .py
    │   │   └── exercises/
    │   │       ├── 38_slices.py
    │   │       ├── 39_my_pizzas_your_pizzas.py
    │   │       └── 40_more_loops.py
    │   ├── 05-tuples/
    │   │   ├── 00-introduction-tuples.md
    │   │   ├── 01_defining_a_tuple.md + .py
    │   │   ├── 02_looping_through_all_values_in_a_tuple.md + .py
    │   │   ├── 03_overwriting_a_tuple.md + .py
    │   │   └── exercises/
    │   │       ├── 41_buffet.py
    │   │       ├── 42_tuple_slices.py
    │   │       └── 43_tuple_statistics.py
    │   ├── 06-styling-your-code/
    │   │   ├── 00-introduction-styling-your-code.md
    │   │   ├── 01_the_style_guide.md + .py
    │   │   ├── 02_indentation.md + .py
    │   │   ├── 03_line_length.md + .py
    │   │   ├── 04_blank_lines.md + .py
    │   │   ├── 05_other_style_guidelines.md + .py
    │   │   └── exercises/
    │   │       ├── 44_pep_8.py
    │   │       └── 45_code_review.py
    │   └── 07-summary.md
    ├── 05-if-statements/
        ├── 00-introduction.md
        ├── 01_a_simple_example.md + .py
        ├── 01-conditional-tests/
        │   ├── 00-introduction-conditional-tests.md
        │   ├── 01_checking_for_equality.md + .py
        │   ├── 02_ignoring_case_when_checking_for_equality.md + .py
        │   ├── 03_checking_for_inequality.md + .py
        │   ├── 04_numerical_comparisons.md + .py
        │   ├── 05_checking_multiple_conditions.md + .py
        │   ├── 06_checking_whether_a_value_is_in_a_list.md + .py
        │   ├── 07_checking_whether_a_value_is_not_in_a_list.md + .py
        │   ├── 08_boolean_expressions.md + .py
        │   └── exercises/
        │       ├── 46_conditional_tests.py
        │       └── 47_more_conditional_tests.py
        ├── 02-if-statements/
        │   ├── 00-introduction-if-statements.md
        │   ├── 01_simple_if_statements.md + .py
        │   ├── 02_if_else_statements.md + .py
        │   ├── 03_the_if_elif_else_chain.md + .py
        │   ├── 04_using_multiple_elif_blocks.md + .py
        │   ├── 05_omitting_the_else_block.md + .py
        │   ├── 06_testing_multiple_conditions.md + .py
        │   └── exercises/
        │       ├── 48_alien_colors_1.py
        │       ├── 49_alien_colors_2.py
        │       ├── 50_alien_colors_3.py
        │       ├── 51_stages_of_life.py
        │       └── 52_favorite_fruit.py
        ├── 03-using-if-statements-with-lists/
        │   ├── 00-introduction-using-if-statements-with-lists.md
        │   ├── 01_detecting_special_items.md + .py
        │   ├── 02_checking_that_a_list_is_not_empty.md + .py
        │   ├── 03_using_multiple_lists.md + .py
        │   └── exercises/
        │       ├── 53_hello_admin.py
        │       ├── 54_no_users.py
        │       ├── 55_checking_usernames.py
        │       └── 56_ordinal_numbers.py
        ├── 04-styling-if-statements/
        │   ├── 00-introduction-styling-if-statements.md
        │   └── exercises/
        │       ├── 57_styling_if_statements.py
        │       └── 58_your_ideas.py
        └── 05-summary.md
    └── 06-dictionaries/
        ├── 00-introduction.md
        ├── 01_a_simple_dictionary.md + .py
        ├── 01-working-with-dictionaries/
        │   ├── 00-introduction-working-with-dictionaries.md
        │   ├── 01_accessing_values_in_a_dictionary.md + .py
        │   ├── 02_adding_new_key_value_pairs.md + .py
        │   ├── 03_starting_with_an_empty_dictionary.md + .py
        │   ├── 04_modifying_values_in_a_dictionary.md + .py
        │   ├── 05_removing_key_value_pairs.md + .py
        │   ├── 06_a_dictionary_of_similar_objects.md + .py
        │   ├── 07_using_get_to_access_values.md + .py
        │   └── exercises/
        │       ├── 59_person.py
        │       ├── 60_favorite_numbers.py
        │       └── 61_glossary.py
        ├── 02-looping-through-a-dictionary/
        │   ├── 00-introduction-looping-through-a-dictionary.md
        │   ├── 01_all_key_value_pairs.md + .py
        │   ├── 02_all_keys.md + .py
        │   ├── 03_keys_in_particular_order.md + .py
        │   ├── 04_all_values.md + .py
        │   └── exercises/
        │       ├── 62_glossary_2.py
        │       ├── 63_rivers.py
        │       ├── 64_polling.py
        │       └── 65_sets.py
        └── 03-nesting/
            ├── 00-introduction-nesting.md
            ├── 01_a_list_of_dictionaries.md + .py
            ├── 02_a_list_in_a_dictionary.md + .py
            ├── 03_a_dictionary_in_a_dictionary.md + .py
            └── exercises/
                ├── 66_people.py
                ├── 67_pets.py
                ├── 68_favorite_places.py
                ├── 69_favorite_numbers.py
                ├── 70_cities.py
                └── 71_extensions.py
```

## Mandatory naming conventions

- Folders (chapters, topics, subfolders): `kebab-case`, lowercase, no accents, no `ñ`, no spaces.
  - Examples: `01-python-crash-course`, `01-getting-started`, `02-variables-and-data-types`.
- `.py` files: `snake_case`, lowercase, numbered with two digits when order matters.
  - Examples: `01_hello_world.py`, `01_naming_and_using_variables.py`.
- `.md` files:
  - Chapter-level docs use `00-introduction.md` and `NN-summary.md`.
  - Subtopic theory files are paired with their `.py` file and share the same base name: `NN_topic_name.md` + `NN_topic_name.py` (for example, `01_checking_for_equality.md` + `01_checking_for_equality.py`).
  - Standard docs such as `README.md`, `AGENTS.md`, and `LICENSE` keep their usual names.
- Chapter folders live under `01-python-crash-course/`. The chapter intro goes in `00-introduction.md` at chapter level. A topic intro goes in `00-introduction-<topic>.md` inside the topic folder.
- Standalone chapter-level sections, such as "A Simple Example", live at chapter root as `NN_name.md + .py` (for example, `01_a_simple_example.md` + `01_a_simple_example.py`) and are placed before the numbered topic folders.
- Exercises live in an `exercises/` folder inside the corresponding topic folder (or at chapter root for a single-topic chapter such as `01-getting-started`). Keep the folder name `exercises/` in both repos.
- Chapter summaries live at chapter root after the last subtopic: `NN-summary.md` in English and `NN-resumen.md` in Spanish (for example, `02-summary.md`, `06-summary.md`).
- Spanish mirror filenames are translated according to the terms used in that repo, except standard items such as `exercises/`, `README.md`, `AGENTS.md`, `LICENSE`, and filenames that remain in English (for example, chapter 1 files).

## Content rules

- Use **only** chapters, topics, subtopics, concepts, and exercises the user provides. Do not invent syllabi or pre-fill future chapters.
- Never write theory, explanations, or examples from memory of the book. Wait for the user to send the actual book text; an outline or image with only titles is not enough.
- Relate folder and file names to the exact chapter/topic/subtopic indicated by the user.
- Make every `.md` title and filename match the subtopic title provided by the user. When the user shares an outline, image, or raw text, check that each heading corresponds to the correct file before writing content.
- Respect user-written solutions: preserve their logic and only adjust formatting, comments, output comments, or translation when requested or required by repository conventions.
- Exercise files contain the prompt as comments unless the user provides a solution or explicitly asks to solve them. Do not solve official book prompts on your own.
- Exercise numbering is global and sequential across chapters (for example, 44, 45, 46, 47). Keep the official exercise number in the top comment (for example, `# Exercise 5-1: ...` or `# Ejercicio 5-1: ...`).
- Extra exercises authorized by the user keep the same global sequential file numbering and use the heading `# Extra Exercise: ...` in English or `# Ejercicio extra: ...` in Spanish instead of an official book number.
- Intentional syntax-error code: leave commented or documented in `.md`, not in `.py`, so `.py` files do not break executions.
- Code comments: brief and clear in English (`python-learning`) or Spanish (`python-learning-spanish`).
- `.py` files may be empty placeholders if content has not been provided yet. Do not leave a `.py` with incomplete code that breaks execution.
- Do not reference appendices, chapters, sections, or files from external books that do not exist in this repository. All internal references must point to files and topics that exist in the repo. Replace mentions of "Appendix C" or book-side helper files (for example, `favorite_languages.py`) with a direct instruction or a reference to a local file.
- Theory and examples come first: the `.md` and `.py` files contain the explanations and runnable examples, and exercises may reference them. Before adding or keeping a reference in an exercise, search the chapter's `.md` and `.py` files to find where the concept or example is actually defined or used, then cite that exact topic/subtopic and file (for example, `01-working-with-dictionaries` / `06_a_dictionary_of_similar_objects.py`). Never reference files that do not exist in the repo.
- Before moving or restructuring large folders, show the proposed tree and confirm. Do not block or reject user-decided changes.
- If you rename a folder or file, update all references in `README.md` and `AGENTS.md` immediately.

## Workflow for adding a new chapter or subtopic

1. Create the chapter folder under `01-python-crash-course/` (e.g., `03-introducing-lists/`), with its translated mirror name in `python-learning-spanish`.
2. Create `00-introduction.md` at chapter level with the chapter theory.
3. If the chapter begins with standalone sections (such as "A Simple Example"), create them at chapter root as `NN_name.md + .py`, before the topic folders. Number topics independently starting from `01-...`.
4. Create topic folders inside the chapter (e.g., `01-what-is-a-list/`) with their translated names in Spanish.
5. Inside each topic folder, create `00-introduction-<topic>.md` first (theory), then the `NN_subtopic.md + .py` pairs.
6. If a topic has exercises, create an `exercises/` folder inside the corresponding topic folder (or at chapter root for a single-topic chapter) and add sequential prompt-only files.
7. Update the progress table in `README.md` with the new chapter row (initial status) and update the repository trees in `README.md` and `AGENTS.md`.
8. Mirror everything in Spanish to `python-learning-spanish` before considering the task complete.
9. When completing a chapter or when the user asks for a summary, create a concise `NN-summary.md` / `NN-resumen.md` at chapter root, mark the row completed, and add links to notes, summary, and exercises.

## Pattern for topics and examples

- Each subtopic normally has a theory file and an executable example file with the same base name: `NN_topic.md` + `NN_topic.py`.
- The `.md` file contains the explanation, concepts, and code snippets with output.
- The `.py` file contains documented runnable code with brief comments and exact output comments.
- Whenever the theory mentions a possible refinement, alternative, or extension as an example (for example, "we could include an if statement..."), implement it as an additional runnable example in the corresponding `.py` file.
- If a subtopic is very short, a single `.py` file is enough only when no separate theory file is needed.
- Standalone examples at chapter root follow the same `.md + .py` pattern.

## Console output comments in `.py` files

- Every `print()` statement in `.py` examples must have a comment showing the exact console output.
  - Inline example: `print(message)   # Output: Hello Python world!`
  - For loops, `if` blocks, or groups of prints, a block comment immediately after the code is accepted:
    `# Output:` followed by each output line.
- Use `# Output:` in the English repo and `# Salida:` in the Spanish repo.
- Examples must only use concepts already explained. No advanced topics.
- Examples can reuse the same code shown in the `.md` theory file, plus additional ones written by the assistant.
- After writing or editing examples, run the script with `python` and compare the terminal output against the comments. If they differ, correct the file.

## Style and PEP 8

- Example code must follow PEP 8: four spaces per indentation level, no tabs, and lines under 80 characters where practical.
- Keep blank line usage reasonable; do not overuse blank lines.
- Output comments count toward line length; split long comments onto another line if needed.

## Execution and environment

- Requirement: Python 3.x (tested with 3.15).
- Run a script: `python ruta/al/archivo.py` (or `python3` on macOS/Linux).
- Optional venv: `python -m venv venv` then activate (`.\venv\Scripts\activate` on Windows, `source venv/bin/activate` on macOS/Linux).
- `.gitignore` covers `__pycache__/`, venvs, and temporals. Do not add ignores without reason.
- No test suite, CI, linter, or formatter configured. Run scripts directly with `python`; do not assume `test`/`lint` commands.
- To verify a script works, run it and compare the terminal output against the `# Output:` comments in the file. If they differ, the file needs correction.

## Progress tracking

- `README.md` contains a progress table.
  - When a chapter is started, add its row with `🚧 In Progress` (English) or `🚧 En progreso` (Spanish) and link the introduction and any existing exercises.
  - When a chapter is completed, update its row to `✅ Completed` / `✅ Completado` and add links to notes, summary, and exercises.
- Do not pre-fill future chapters in the table.
- Keep the repository trees in `README.md` and `AGENTS.md` synchronized with the actual files.

## Final verification checklist

Before considering a task complete:

- Run every modified `.py` file with `python` and compare its output with the comments.
- Verify every `print()` has an exact output comment.
- Verify each `.md` heading matches its filename and subtopic.
- Verify naming conventions and PEP 8 rules are respected.
- Verify references in exercises and prompts point to existing topics/files in the repo (search the `.md` and `.py` theory and examples first).
- Verify all links in `README.md` point to files that exist.
- Verify `README.md` and `AGENTS.md` are updated in both repos.
- Verify English and Spanish repos have matching folder-tree shapes and equivalent files.

## Spanish mirror (keep in sync)

- `python-learning` is the Git repository; docs in English.
- `python-learning-spanish` at `C:\dev\python-learning-spanish` mirrors the repository content in Spanish (`README.md`, `AGENTS.md`, `LICENSE`, and chapter files), without `.git` or `.gitignore`.
- Every change to `python-learning` must be mirrored in Spanish: same structure, docs translated to Spanish.
- Always edit `python-learning` (English) first, then translate and mirror to `python-learning-spanish`. Never edit only the Spanish copy without reflecting the change in English.
- The folder tree must be identical between both repositories. File names may differ in language (translated in the Spanish repo), but the tree shape must match.
- `exercises/` keeps the same name in both repos.
- Code examples and printed strings usually remain in English; prose, headings, comments, and output labels are translated (`# Output:` becomes `# Salida:`).
