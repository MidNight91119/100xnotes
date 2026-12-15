# Week 15 · Verifiable rewards

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 141–149.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Spend tokens on a hard question | 9-11, 13-19 | [13](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa#scrollTo=NfHrhJg76M6X) |
| 2 | What can a verifier check? | 21-27 | [7](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa#scrollTo=BwMJ9iE_6M6W) |
| 3 | Take a reward score apart | 26-27, 40-42 | [9](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa#scrollTo=X9bJ-k8u6M6W) |
| 4 | Compare replies to one prompt | 32-36 | [16](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa#scrollTo=e9_jGlhf6M6Y) |
| 5 | How far should the policy move? | 34-35, 38, 47 | [23](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa#scrollTo=ALe_Cynb6M6Y) |
| 6 | Diagnose a silent reward signal | 40-47 | [25](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa#scrollTo=LPkBdoMg6M6Y) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Clip a win and a loss

Does the same ratio limit both signs of advantage equally?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
[1.2, -1.5]
```

A ratio of 1.5 falls outside the upper bound of 1.2. The smaller product wins for each sign. For a negative advantage, the raw product is smaller, so the loss stays at -1.5.

Clipping before multiplying misses the sign change. Compare both products after multiplication.

**Variation**  What happens if the new probability drops to 0.125?  The ratio is 0.5 and the output becomes [0.5, -0.8].

</details>

## Exit question

Four different replies each score 1. What follows from their group rewards?

- A. The mean is zero
- B. No relative reward preference
- C. The replies are identical

<details><summary>Show the answer</summary>

B. The mean is one, so each reward minus that mean is zero.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1OL4HC1qJDUoojQopGJPMO77qZpGsDLe8/view) · [Colab](https://colab.research.google.com/drive/10nKO6a5pp5owF_O8bMkHeUBHiMt-doZa)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
