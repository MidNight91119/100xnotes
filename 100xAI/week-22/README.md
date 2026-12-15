# Week 22 · Building a workflow engine

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 195–203.** References in the board use this week’s own page numbers.

## Reading order

The assignment has a brief and two linked projects. The runner design and prompt-based example have different contracts. The Python lab isolates readiness without executing any commands.

| PDF page and frame | Lesson | Assignment focus | Notebook cell |
| --- | --- | --- | --- |
| 1 | Two versions of a workflow | Brief | — |
| 2 | Draw the diamond | DAG | — |
| 3 | Who owns a step's status? | State | — |
| 4 | Lease a runner and release it | Runner | — |
| 5 | Two queues form one loop | Queues | — |
| 6 | Waves versus individual events | Example | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Trace a ready set

After A and B finish, is D ready in the diamond graph?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
C
```

The pending step C has all its parents in the completed set. D still requires C, so the resolver returns one eligible step. Completed steps cannot be scheduled again here.

Checking for just one successful parent would release D too early.

**Variation**  Now mark C complete too. What prints?  D. All of its parent IDs are present.

</details>

## Exit question

Which item proves that a prerequisite finished successfully?

- A. A queued event
- B. A running event
- C. A completed result

<details><summary>Show the answer</summary>

C. Eligibility depends on the successful result recorded for the parent.

</details>

## Course sources

[Assignment brief](https://brindle-goal-102.notion.site/Build-a-Mini-Workflow-Orchestration-Engine-37d46b36b2e980b4aa95df09bfa31019) · [Starter](https://github.com/rahul-MyGit/contest-2) · [Class example](https://github.com/100xdevs-bootcamp-1/13-june-assignment)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
