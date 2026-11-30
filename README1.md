# Study Task Planner

Plans study time and tracks completed work.

## How to run

Put `main.py` and `tasks.txt` in the same folder and run `main.py`. Choose 9 to load the sample data.

## Features

1. Manage tasks: add, edit and search by course (menu 1 to 3)
2. Track study: record study sessions and mark tasks completed (menu 4 and 5)
3. Daily plan: choose unfinished tasks that fit a time budget (menu 6)
4. Course summary: completed and unfinished tasks and estimated vs actual minutes per course (menu 7)

Save and Load (menu 8 and 9) keep the tasks in `tasks.txt`.

## Menu choices

1. Add task: ID, course, priority (1 is highest, 3 is lowest) and estimated minutes
2. Edit task: change a task's priority and estimated minutes
3. Search by course: show all tasks for one course
4. Record study session: add minutes to a task and show its total actual minutes
5. Mark task completed
6. Daily plan: choose unfinished tasks by priority, then ID, that fit the daily budget
7. Course summary: completed and unfinished counts, and estimated vs actual minutes for completed tasks
8. Save to `tasks.txt`
9. Load from `tasks.txt`
0. Exit

Each line in `tasks.txt` is `ID,course,priority,estimate,completed,session1,session2,...`

## How to test

Load the sample data, then follow `tests.md`. To test a missing file, rename `tasks.txt` and choose 9, then rename it back. Test 12 saves a new task into `tasks.txt`, so restore the original sample file afterwards.

## Who did what

- Rovan: Feature 1 (Manage tasks: add, edit, search by course) and Feature 2 (Track study: record sessions, mark completed). Wrote `StudyTask`, `add_task`, `edit_task`, `search`, `record_session`, `complete_task`
- Sacha: Feature 3 (Daily plan) and Feature 4 (Course summary), and Save/Load. Wrote `make_plan`, `summary`, `save`, `load`, `read_int`
- Shared: menu (`main`), testing and combining the code
