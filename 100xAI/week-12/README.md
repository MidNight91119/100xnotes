# Week 12 · Fine-tuning I

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 114–122.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Which part needs to change? | 3-6, 39 | [39](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7#scrollTo=pYZJEeBYuBuj) |
| 2 | Split reports before you cut them | 29-32 | [17](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7#scrollTo=Kz7OyHHSuBuf) |
| 3 | A compact update to a frozen matrix | 13-18, 33 | [22](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7#scrollTo=iEWXKEOHuBug) |
| 4 | Fit an update into memory | 10, 20-24, 33 | [24](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7#scrollTo=H6k202d-uBug) |
| 5 | What does lower perplexity prove? | 23, 30, 34 | [9](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7#scrollTo=c0UJc2FOuBue) |
| 6 | Did specialization have a cost? | 25-28, 37 | [37](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7#scrollTo=Xl1XiGmwuBui) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Weight losses by target count

Which perplexity accounts for the number of scored tokens?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
4.0 5.66
```

The harder chunk has three times as many targets. Giving both chunks equal weight understates the combined mean loss. Exponentiate the token-weighted loss to get 5.66.

A short chunk and a long chunk need different weights. Count scored targets before averaging.

**Variation**  What if both chunks contain 6 targets?  Equal weighting is now correct and both scores are 4.0.

</details>

## Exit question

A document appears in both splits through overlapping chunks. What fixes the design?

- A. Use a larger adapter rank
- B. Split at document level first
- C. Train for fewer updates

<details><summary>Show the answer</summary>

B. Assigning whole reports first prevents neighbouring windows from crossing the evaluation boundary.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1flr83qaKpJflb2oVvyJ3XS0A2_4vc6C0/view) · [Colab](https://colab.research.google.com/drive/1FGL29xeEMvDZ3gXeIsFmraP30gZksmf7)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
