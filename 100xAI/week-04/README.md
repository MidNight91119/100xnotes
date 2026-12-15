# Week 04 · Transformers II

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 42–50.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | One token plays three roles | 24-28 | [52](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK#scrollTo=E5tQLbO0dbHI) |
| 2 | Read an attention score | 28-30 | [55](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK#scrollTo=77NHjwwEdbHI) |
| 3 | Turn scores into shares | 29-30 | [58](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK#scrollTo=MLkLLyrGdbHI) |
| 4 | Move information with values | 29-31 | [64](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK#scrollTo=sX3iWpIUdbHJ) |
| 5 | Reuse the past during decoding | 33-38 | [66](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK#scrollTo=ZVYZ8HiQdbHJ) |
| 6 | Run several heads in parallel | 39-42 | [66](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK#scrollTo=ZVYZ8HiQdbHJ) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Shift an attention row

How much does adding 1,000 to every score change the weighted output?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
3.0 3.0
```

The score gap stays at ln(3), so the first value keeps three quarters of the weight. Subtracting the maximum before exponentiation keeps the arithmetic manageable.

Large raw exponentials may overflow. Shift each query row by its own maximum first.

**Variation**  What if both scores are equal?  The output becomes 5.0, the average of 1 and 9.

</details>

## Exit question

A head has 5 tokens, key width 4 and value width 6. What shape is its output?

- A. 5 x 4
- B. 5 x 5
- C. 5 x 6

<details><summary>Show the answer</summary>

C. The 5 x 5 weights mix five value rows of width six.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1opPJYcDjthlw9cnNyYh0Dcuyj09toPrQ/view) · [Colab](https://colab.research.google.com/drive/1GI4cHskjgsmT1KupN5shNXa51ZcOyPWK)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
