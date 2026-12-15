# Week 06 · What changed since 2017

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 60–68.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Normalize a token's scale | 2-5 | — |
| 2 | Keep a direct path through depth | 2-3, 6, 13 | — |
| 3 | Gate a feed-forward update | 3, 7, 13-14 | — |
| 4 | Rotate a query and a key | 8-10 | — |
| 5 | Count the cost of a long prefix | 11-12 | — |
| 6 | Let queries share stored context | 11-14 | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Move both clock hands

With a quarter turn per slot, does shifting both positions change the score?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
1 1 -2
```

The first two readings keep a one-slot gap. Turning both arrows together preserves their dot product. Going from a one-slot gap to two slots changes the score.

Rotate both the query and the key. Moving only one arrow changes the relative position.

**Variation**  What score do equal slots give?  2. Both vectors rotate together, preserving the original dot product.

</details>

## Exit question

Which change directly cuts cache storage at fixed depth, width and token count?

- A. Pre-normalize each branch
- B. Share keys and values
- C. Rotate query pairs

<details><summary>Show the answer</summary>

B. Sharing reduces the number of distinct key and value vectors that need storage.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1DEEMKix6eyi_PQE0XWuooksY6_jym6e-/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
