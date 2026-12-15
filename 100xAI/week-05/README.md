# Week 05 · Tensors and PyTorch

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 51–59.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Name each tensor axis | 4-11, 28 | [20](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT#scrollTo=ide8GXcHwqa-) |
| 2 | A matrix moves an arrow | 12-17, 19-20 | [26](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT#scrollTo=8wQ8gg78wqa_) |
| 3 | Matching shapes in PyTorch | 22, 27-29 | [47](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT#scrollTo=COG8nk7nwqbA) |
| 4 | Follow a gradient backward | 22-23, 30-33 | [51](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT#scrollTo=mRF5D637wqbB) |
| 5 | Turn pixels into digit scores | 34-35, 38-39 | [66](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT#scrollTo=yKWDKX57wqbC) |
| 6 | One update, then a fair test | 23, 36-39 | [68](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT#scrollTo=REEckbIewqbC) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Check a gradient without PyTorch

Can two nearby forward passes recover the slope of a curved loss?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
4.0 4.0
```

The loss is a squared error with a minimum at 3. At 5, its slope is 4. Two points equally spaced around 5 give that exact slope for this quadratic.

The two samples lie 2h apart. Dividing their difference by h would double the gradient.

**Variation**  What happens at x = 1?  Both methods give -4.0. Increasing x now reduces loss.

</details>

## Exit question

A dense layer has 12 inputs, 4 outputs and a bias per output. How many parameters?

- A. 48
- B. 52
- C. 60

<details><summary>Show the answer</summary>

B. Each of four output rows needs 12 weights and one bias.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1kwR7-MmcYeNrI_M4zSkKyNl3108WWBPq/view) · [Colab](https://colab.research.google.com/drive/1V5qEIwUu4fD6jfTR_x_L3BlEeJwAYvsT)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
