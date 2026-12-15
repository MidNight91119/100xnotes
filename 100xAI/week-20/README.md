# Week 20 · Reading research papers

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 177–185.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Give a paper ten minutes | 4-5, 17-20 | — |
| 2 | Build an evidence trail | 7-15 | — |
| 3 | Isolate the useful change | 12-15, 22-28 | — |
| 4 | Read symbols as instructions | 32-38 | — |
| 5 | Take a formula apart | 40-47 | — |
| 6 | Put a paper's claim to work | 51-58, 60-62 | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Detect an interaction

Does one extra module help equally under both data settings?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
3 7 4
```

The two rows hold accuracy percentages before and after adding a module. The gains are three and seven points. Their difference says the measured gain is four points larger with more data.

Comparing opposite corners changes two things. Subtract within each row before comparing gains.

**Variation**  What if the final score is 81 instead of 85?  The gains are 3 and 3, so their difference is zero.

</details>

## Exit question

A paper changes both data and architecture. What isolates the effect of architecture?

- A. Compare with a smaller baseline
- B. Read the best generated answer
- C. Hold data fixed across models

<details><summary>Show the answer</summary>

C. Keeping data and other conditions fixed makes the architecture the intended difference.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1vpwWb_MzqS-TApTXI0lHMYaoGyN-WR8X/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
