# Week 23 · Hugging Face end to end

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 204–212.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | What belongs on the Hub? | 2-6 | — |
| 2 | How weights travel | 7-8 | — |
| 3 | Match a tokenizer to its model | 9-13 | — |
| 4 | Choose the training pieces | 12-18 | — |
| 5 | Where does inference run? | 19-24 | — |
| 6 | Evaluate before you share | 25-31 | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Find the storage savings

How many unique chunks do two snapshots require?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
12 8
```

The first eight chunk IDs are shared. Combining the two sets leaves twelve distinct IDs rather than twenty separate copies. Equal-size chunks make the difference easy to count.

A byte-level ratio needs actual sizes when the chunks differ.

**Variation**  What if the second snapshot has no overlap?  There are twenty unique chunks and zero shared chunks.

</details>

## Exit question

What fixes a model's token-to-ID mapping for a reproducible run?

- A. A pinned tokenizer
- B. A faster GPU
- C. A new demo layout

<details><summary>Show the answer</summary>

A. The tokenizer defines which integer corresponds to each piece of input.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1DrbO9w1S-wBMtC9lKqP81maNFe29bzX-/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
