# Week 11 · Recursive language models

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 105–113.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Keep the large input outside | 2-4 | [8](https://colab.research.google.com/drive/13iLqgUNO5UDlWZfpDqDZrswakANtGLrB#scrollTo=NjNV49bFPGpD) |
| 2 | Make the loop stop for a reason | 3-5 | [11](https://colab.research.google.com/drive/13iLqgUNO5UDlWZfpDqDZrswakANtGLrB#scrollTo=Ta5YQIN9PGpE) |
| 3 | Count with a rule you can audit | 3-4, 6 | [4](https://colab.research.google.com/drive/13iLqgUNO5UDlWZfpDqDZrswakANtGLrB#scrollTo=RgYCdBW8PGpB) |
| 4 | Delegate judgement in small groups | 3-5 | [16](https://colab.research.google.com/drive/13iLqgUNO5UDlWZfpDqDZrswakANtGLrB#scrollTo=tH_k1hfcPGpF) |
| 5 | Measure the cost of recursion | 5-7 | [19](https://colab.research.google.com/drive/13iLqgUNO5UDlWZfpDqDZrswakANtGLrB#scrollTo=yfo7A4ETPGpG) |
| 6 | Find a symbol or discover a concept? | 8-13 | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Combine partial results carefully

What fraction of reviews were positive across both groups?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
0.56 0.3
```

One group contains just two reviews while the other has eight. An equal average gives each group the same influence. Pooling positive counts gives each review the same influence.

A mean of subgroup means is valid for a per-review result when the group sizes are equal.

**Variation**  What if the groups had 4 of 5 and 1 of 5 positive?  Both methods give 0.5 because the sizes match.

</details>

## Exit question

The exact expected count is 12. Which check correctly rejects a reply of 112?

- A. Look for the characters 12
- B. Compare parsed integers
- C. Accept any three-digit answer

<details><summary>Show the answer</summary>

B. The string 112 contains 12, while the numeric values differ.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1zs1bkDSuDgE_7NQd95Meiy7k6K8RU8Y6/view) · [Colab](https://colab.research.google.com/drive/13iLqgUNO5UDlWZfpDqDZrswakANtGLrB)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
