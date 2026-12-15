# Week 16 · RL environments for LLMs

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 150–158.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Build a coding environment | 4-9 | [12](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE#scrollTo=3f-g_vzzn1nG) |
| 2 | Find the failing layer | 8-9, 18 | [19](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE#scrollTo=0ySJUscxn1nH) |
| 3 | How strong is a passing test? | 7-9, 11, 25 | [8](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE#scrollTo=RkFnilAHn1nF) |
| 4 | Wire a weighted rubric | 13, 19 | [27](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE#scrollTo=2bTkInwzn1nI) |
| 5 | Repair a reply with feedback | 8, 20-21 | [34](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE#scrollTo=MIoaUHJxn1nI) |
| 6 | Compare models on equal terms | 3, 10, 19, 22-23 | [40](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE#scrollTo=Vb4W1Ldk92e-) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Find a lucky shortcut

Which new lists expose a shortcut for finding the largest value?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
3 5 [4, 5]
```

Picking the last item works for three sorted examples. Lists four and five put the largest number earlier. Only three of the five cases now pass even though the rule stayed fixed.

Many examples can share one blind spot. Vary the position of the largest value in a test suite.

**Variation**  What if the last list becomes [6, 6, 6]?  The last item now ties for largest. Four pass and only case 4 fails.

</details>

## Exit question

A parser change raises scores on saved replies. Which claim is supported?

- A. The model learned new rules
- B. The task became easier
- C. The grading path changed

<details><summary>Show the answer</summary>

C. The replies were fixed. Compare the extracted code before attributing gains to model quality.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1xluPAQXjXXA3eRlNkzieTD7BNb2pUefb/view) · [Colab](https://colab.research.google.com/drive/10OsnR_9ItWWC2a7j6TlSDd9uVkgRHgfE)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
