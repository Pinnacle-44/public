# The Foundry

Problem banks, graders, and remediation sets produced to train and evaluate the builder seats of Pinnacle-44, from beginner level upward. The Foundry is a production line for agent training material; it is not a personal study program.

- Period: November 2026
- Contents: three weekly sets, one SQL track, two remediation sets, one skill tag map

## Contents

- `week1/`, `week2/`, `week3/` — Weekly sets. Each contains the problem bank (`bank.py`), the queue, starter files, build and grading tools (`tools/`), and SHA-256 sums. Subjects: Python, JavaScript, SQL, and generated drills.
- `sql/` — Second SQL set: bank, seed-database builder, and grader. Sets are graded against multiple databases, including seeds not included in the published set.
- `remed_ds/`, `remed_sl/` — Remediation sets: data structures; strings and lists.
- `tags/` — Tag map assigning each problem to the skill it tests.

## Production rules

- No problem may require a tool that no completed reading in the set has taught.
- Each set sequences notes-open work before unaided timed work.
- Every set is reviewed after grading, correct answers included.
- Each set ships with deliberately incorrect solutions as controls. If a control passes the grader, the grader is at fault.

Hidden tests and answer keys are not published.
