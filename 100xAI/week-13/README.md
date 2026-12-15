# Week 13 · Fine-tuning II

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 123–131.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Build an instruction example | 3-7, 13-15 | [12](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505#scrollTo=6LcX48aAxEpU) |
| 2 | Which tokens earn a loss? | 8-10 | [17](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505#scrollTo=xSkwoE5PxEpW) |
| 3 | Teach the model when to stop | 10-11, 15 | [24](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505#scrollTo=490ZYkWExEpf) |
| 4 | Keep or merge the adapter? | 12, 16-17 | [27](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505#scrollTo=1R8Aaw-WxEpf) |
| 5 | Audit a synthetic training pair | 18-22 | [36](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505#scrollTo=PlsLgOloxEpk) |
| 6 | Does the model really follow requests? | 23-27 | [40](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505#scrollTo=GgFOzBGqxEqB) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Find the first trained prediction

Which earlier positions predict the labelled answer and stop?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
[(2, 8), (3, 9)]
```

In this toy sequence, positions start at zero. Three ignored labels precede answer token 8 and stop token 9. The model uses each earlier position to predict the next token.

The first active label is at index 3. Its prediction comes from position 2, the last prompt token.

**Variation**  If the answer label becomes -100, which prediction survives?  Only (3, 9), the prediction for the stop marker.

</details>

## Exit question

Which check confirms that only response targets contribute to a training batch?

- A. Inspect the rendered template
- B. Inspect the training labels
- C. Count the prompt characters

<details><summary>Show the answer</summary>

B. The actual labels reveal which token positions are ignored by the loss function.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1EfwjyT-1THzxANVWc2GQ55tebivR0phF/view) · [Colab](https://colab.research.google.com/drive/1RdNKrolUyivGYLXiO4syLxIkPUHgg505)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
