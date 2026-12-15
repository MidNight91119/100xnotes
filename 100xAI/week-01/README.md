# Week 01 · The course of AI

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 12–20.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Where does learning happen? | 2-16 | — |
| 2 | Why scale changed the picture | 16-20, 45-47 | — |
| 3 | From word counts to context | 21-25 | — |
| 4 | Why represent words as vectors? | 26-32 | — |
| 5 | From recurrence to attention | 33-40 | — |
| 6 | One prediction becomes a reply | 40-47 | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Greedy choices can lose

Does the best first token also begin the most likely two-token path?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
B 0.36
```

The A branch starts with probability 0.6 but its best next choice has probability 0.55. The B branch starts at 0.4 and continues at 0.9, giving a higher joint score.

Compare products along each path. A large first factor can be outweighed by the second.

**Variation**  Raise A's continuation to 0.7. Which path wins now?  A wins with 0.42, above B at 0.36.

</details>

## Exit question

Which operation turns several visible values into one contextual result?

- A. Sort the vocabulary
- B. Count sentence lengths
- C. Take a weighted sum

<details><summary>Show the answer</summary>

C. Attention weights determine each value's contribution.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1B8Dltp-P_-ZFuf_On_FcwJFLYVTyNN5T/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
