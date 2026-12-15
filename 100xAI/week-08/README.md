# Week 08 · From APIs to agents

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 78–86.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Read one model response | 1-4 | [7](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp#scrollTo=To7KWsiYUnWz) |
| 2 | Give a chat its history | 3-5 | [11](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp#scrollTo=2meL50bzUnW0) |
| 3 | Complete a tool call | 4-6 | [18](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp#scrollTo=y9lxhQDxUnW1) |
| 4 | Let observations change the plan | 4-6 | [25](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp#scrollTo=WuDE7F7EUnW1) |
| 5 | Find the cost of another turn | 4-6 | [32](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp#scrollTo=NvYLpX2JUnW2) |
| 6 | Verify a coding agent's work | 2-3, 5-7 | [35](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp#scrollTo=So-JMhQuUnW3) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Catch a retry loop

How many mock requests get through if an identical request is blocked?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
2 repeated
```

Only two distinct mock lookups pass. When the same city appears a second time, the guard ends this toy loop before a third lookup. A stop reason helps explain partial results.

Compare the tool name and arguments together. Checking only the name would block a new city too.

**Variation**  What if the third city becomes Lima?  All three lookups pass and the stop reason stays finished.

</details>

## Exit question

A tool returns an error on the final allowed turn. What is the sound result?

- A. Claim the intended action ran
- B. Report the unresolved failure
- C. Invent a plausible observation

<details><summary>Show the answer</summary>

B. A limit stops the loop. Only a verified result supports a claim of completion.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1IbDRyLBotw3cAoobDw9KTsnHrSzOINy0/view) · [Colab](https://colab.research.google.com/drive/1X6Tl1VZ9FFBgyt0YgMJDv6vJpb4hu-cp)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
