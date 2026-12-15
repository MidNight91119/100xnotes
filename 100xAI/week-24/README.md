# Week 24 · LLM observability

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 213–221.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Where did the time go? | 3-6 | 7 |
| 2 | A trace is a tree of intervals | 7-11 | 12 |
| 3 | How trace data travels | 12-22 | 11 |
| 4 | Which boundary should you record? | 23-26 | 19 |
| 5 | Attach an evaluation to a trace | 27-30 | 24 |
| 6 | When the last trace vanishes | 23-31 | 31 |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

The notebook is referenced by cell number only. Use the offline exercise here for practice.

## Measure a parallel trace

How much wall time do these overlapping spans cover?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
500 800
```

Both operations start at zero. Their union lasts five hundred milliseconds. Adding the two span durations counts the first three hundred milliseconds twice.

Total work and elapsed time answer different questions.

**Variation**  Move the second span to (300, 800). What changes?  Both elapsed time and total work now equal 800 ms.

</details>

## Exit question

What identifies the single run that a later grader should score?

- A. A model name
- B. A trace ID
- C. A session shared by many turns

<details><summary>Show the answer</summary>

B. The trace ID selects one request and its operations.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1MseRAsCny5YlSP_YnSX6HWEkbTNVChB2/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
