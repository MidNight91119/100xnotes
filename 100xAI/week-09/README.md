# Week 09 · RAG from the ground up

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 87–95.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Bring the evidence to the model | 2-3, 11 | [14](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx#scrollTo=Vxz018VLUyFr) |
| 2 | Where should a document break? | 4-5, 12 | [8](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx#scrollTo=yspOSkaKUyFq) |
| 3 | Give each passage an address | 4, 6-7 | [34](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx#scrollTo=Eeyl5oYpUyFs) |
| 4 | Measure closeness with vectors | 7 | [13](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx#scrollTo=oDCuEvGdUyFr) |
| 5 | Fuse two lists without mixing units | 8 | [25](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx#scrollTo=_dz_LiJMUyFs) |
| 6 | Which evidence wins a prompt slot? | 9-12 | [44](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx#scrollTo=l5_HB0MKUyFw) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Filter before truncation

How many current passages survive each search order?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
1 2
```

The first two matches contain only one current passage. Filtering first removes the older edition, so both available slots go to current material.

A short result list can come from filtering too late. Check both orders on the same ranking.

**Variation**  What if k becomes 3?  Both routes retain the same two current passages.

</details>

## Exit question

A relevant passage ranks 15th. Only 10 reach the reranker. What could help?

- A. Raise the candidate limit
- B. Shorten the final answer
- C. Change the answer tone

<details><summary>Show the answer</summary>

A. A wider first pass can admit the passage. The other choices leave the candidate set unchanged.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1iXEJe4LTdjKIuudECf8szyciiqnooCZW/view) · [Colab](https://colab.research.google.com/drive/1vaaXrsHyOuqtpArFdGbiT8My5Ucs7mnx)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
