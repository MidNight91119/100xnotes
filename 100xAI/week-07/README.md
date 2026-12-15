# Week 07 · Training your first model

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 69–77.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Make targets from the text | 2-5 | [8](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU#scrollTo=LseJwBcAG46d) |
| 2 | Hide the answer during training | 16-23 | [15](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU#scrollTo=ea6-JvZgG46f) |
| 3 | Follow one attention block | 10-20, 23 | [15](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU#scrollTo=ea6-JvZgG46f) |
| 4 | Build the character predictor | 6-9, 24-32 | [22](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU#scrollTo=fD1YamxPG46f) |
| 5 | Train and check generalization | 9, 33-36 | [28](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU#scrollTo=bQi0IO9AG46g) |
| 6 | Generate one character at a time | 37-40 | [31](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU#scrollTo=yWqa3TwaG46g) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Predict from a tiny corpus

Which letter follows a most often, and what is its estimated probability?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
b 0.75
```

The four observed transitions out of a lead to b three times and c once. The final a has no next character, so it contributes no transition to the denominator.

Count only pairs with a known next character. Counting every a would include the final unmatched one.

**Variation**  What if we append c to the text?  The new pair is ac. The share for b drops to 3/5.

</details>

## Exit question

Which change leaks future information while predicting the next character?

- A. Sharing the output table
- B. Disabling dropout in validation
- C. Removing the causal mask

<details><summary>Show the answer</summary>

C. The next input slot often contains the target, so an unrestricted query can read the answer.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1UfPaCMnt1Cq1hKNZJUFjWrx76B8bLuRw/view) · [Colab](https://colab.research.google.com/drive/1t1k3cwSyOUQ48cSVziiS9SAtNzeoudwU)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
