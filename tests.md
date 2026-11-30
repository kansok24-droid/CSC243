# Test record

Load the sample `tasks.txt` (choice 9) before each test, except tests 9 and 10. After test 9, rename the file back to `tasks.txt`. After test 12, restore the original sample `tasks.txt`, because the test saves task 7 into it.

| # | Feature | Input | Expected result | Actual result | Pass? | Tester |
|---|---|---|---|---|---|---|
| 1 | Add (valid) | 1, ID 7, MATH, priority 1, 40 min | Task added. | Task added. | Yes | Rovan |
| 2 | Add (duplicate) | 1, ID 1, MATH, priority 1, 40 min | Task ID already exists. No change. | Task ID already exists. | Yes | Rovan |
| 3 | Edit (invalid) | 2, ID 3, priority 0, 60 min | Priority must be 1 to 3... Task 3 unchanged. | Same as expected | Yes | Rovan |
| 4 | Search | 3, mth201 | Tasks 3 and 5 shown | Tasks 3 and 5 shown | Yes | Rovan |
| 5 | Session (negative) | 4, ID 2, -5 | Minutes must be more than 0. | Minutes must be more than 0. | Yes | Rovan |
| 6 | Session and complete | 4, ID 2, 30, then 5, ID 2 | Total actual minutes: 50, then Task completed. | Same as expected | Yes | Rovan |
| 7 | Plan (exact limit) | 6, 120 | Tasks 3 (90) and 6 (30). Task 2 (45) skipped. | Tasks 3 and 6 | Yes | Sacha |
| 8 | Plan (negative) | 6, -5 | Budget must be more than 0. | Budget must be more than 0. | Yes | Sacha |
| 9 | Load (missing file) | Rename tasks.txt, then 9 | File not found. Nothing was loaded. | Same as expected | Yes | Sacha |
| 10 | No records | Start without loading, 3, CSC243 | No tasks found. | No tasks found. | Yes | Sacha |
| 11 | Summary | 7 | CSC243: 1 completed, 1 unfinished, estimated 60, actual 70, difference 10 | Same as expected | Yes | Sacha |
| 12 | Save and Load | 1, ID 7, MATH, priority 1, 40 min, then 8, exit, run again, 9, then 3, MATH | Task 7 shown | Task 7 shown | Yes | Sacha |
| 13 | Menu (invalid) | 12, then 1 and abc as the ID | Invalid choice. then Please enter a whole number. | Same as expected | Yes | Both |
