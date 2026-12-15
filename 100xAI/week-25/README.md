# Week 25 · Computer use agents

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 222–230.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | What does the model actually see? | 1-4 | 7 |
| 2 | Build the feedback loop | 4-6 | 12 |
| 3 | Measure a grounding error | 6-8 | 16 |
| 4 | Turn pixels into choices | 9-10 | 20 |
| 5 | Read a native tool trajectory | 11-13 | 24 |
| 6 | Compare two agents honestly | 14-21 | 28 |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

The notebook is referenced by cell number only. Use the offline exercise here for practice.

## Verify a proposed point

Which points land inside this half-open target?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
[True, False, False]
```

The left and top boundaries are included. The right edge at x = 160 and the bottom at y = 80 are excluded by the stated convention. The center is inside.

A screenshot coordinate must be interpreted in the same frame as its target box.

**Variation**  Would (100, 40) pass this test?  Yes. The top-left corner belongs to this rectangle.

</details>

## Exit question

A model names the field correctly but points outside its box. What failed?

- A. Grounding
- B. The step budget
- C. The task description

<details><summary>Show the answer</summary>

A. The intended control was recognized but mapped to the wrong location.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1Q0a0QhHkjOzr9QGcyyqFh-n8SYubHLXF/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
