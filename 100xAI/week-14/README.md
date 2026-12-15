# Week 14 · Fine-tuning III

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 132–140.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | How to read a preference pair | 4-8, 20-21, 40 | [11](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF#scrollTo=zVCK7ZmKTFLq) |
| 2 | Turn comparisons into scores | 14-15, 22-23 | [27](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF#scrollTo=E3zSyxTOTFLs) |
| 3 | The online feedback loop | 11, 18, 24-29 | [27](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF#scrollTo=E3zSyxTOTFLs) |
| 4 | The direct preference calculation | 31-36, 46 | [15](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF#scrollTo=OVj9gOxWTFLr) |
| 5 | Read the preference training settings | 34, 36-39, 42 | [14](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF#scrollTo=o9Yub3ykTFLr) |
| 6 | Is the preference gain real? | 29, 42, 46 | [21](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF#scrollTo=zN_dTTh7TFLr) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## When a raw win loses its margin

Which pair improves relative to the reference policy?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
[-1, 2]
```

For pair one the policy prefers the chosen answer by 2 log units, down from 3. For pair two it still trails by 1, an improvement from trailing by 3.

A positive relative margin can coexist with a negative raw gap. Track the two quantities separately.

**Variation**  If the two policy gaps double, what are the new margins?  The margins become [1, 1].

</details>

## Exit question

Relative log gains are 2 for chosen and 1 for rejected. At beta 0.1, what is the margin?

- A. 0.1
- B. 0.2
- C. 0.3

<details><summary>Show the answer</summary>

A. The relative gain is 2 minus 1. Scaling that difference by 0.1 gives 0.1.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1s8TaEOB93OnqSsc_vgwu_NMu_GYhgE-m/view) · [Colab](https://colab.research.google.com/drive/1k2G-0ipWzR6ZYttMga-LqrV3jE1gyXoF)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
