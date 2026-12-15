# Week 21 · LangGraph

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 186–194.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Read a graph like a program | 3-5, 7-13, 24 | [5](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw#scrollTo=Ms0QOB0Kclhh) |
| 2 | Close the tool loop | 11, 25-27 | [10](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw#scrollTo=0w98Be6Kclhi) |
| 3 | Remember a conversation | 16-18, 28, 34 | [13](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw#scrollTo=VvPC_-SGclhi) |
| 4 | Pause before an action | 19-21, 29 | [16](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw#scrollTo=55t6gh2Bclhi) |
| 5 | Replay or fork a checkpoint | 16-17, 22, 30 | [22](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw#scrollTo=lGyTELNRclhi) |
| 6 | Route work to a specialist | 15, 31-33, 41 | [24](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw#scrollTo=QMkvpUfpclhi) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Test the approval edge

How many times does each routing rule reach the tool node?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
3 1
```

The first rule always selects the tool node. The second sends only the approved decision there. Counting visits lets you check the route without running any real tool.

A refusal message cannot change a fixed edge. Test which node the decision actually selects.

**Variation**  If every decision is no, what does each count show?  The fixed route still has 3 visits. The conditional route has 0.

</details>

## Exit question

A tool call needs human approval. What best demonstrates safe refusal?

- A. A cancellation sentence
- B. A saved checkpoint
- C. Zero tool calls on the no path

<details><summary>Show the answer</summary>

C. Observe the effect in a controlled test. A message or snapshot alone cannot show which node ran.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1l6_fD6aH-8ccHM72x4bkqzQu_agwTqBi/view) · [Colab](https://colab.research.google.com/drive/1oH6m5Ib3R69duTO8lDkYESqQ-ZUOfNVw)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
