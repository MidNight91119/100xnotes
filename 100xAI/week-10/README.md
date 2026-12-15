# Week 10 · RAG in practice

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 96–104.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | Stress-test a long prompt | 2-5 | [7](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS#scrollTo=zPPRm_s79_l3) |
| 2 | Budget context for useful evidence | 5, 8, 10 | [21](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS#scrollTo=zrfesR9d9_l5) |
| 3 | Why two search lists disagree | 8-9 | [15](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS#scrollTo=XD63vQAP9_l4) |
| 4 | Can you trust the reranker? | 8, 10 | [17](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS#scrollTo=d_iCnhuZ9_l4) |
| 5 | Search with a hypothetical answer | 11 | [19](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS#scrollTo=Guop-sS99_l4) |
| 6 | Navigate a document as a tree | 12-14 | [32](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS#scrollTo=vwY1eez09_l6) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Can a shortlist waste a slot?

Which shortlist covers both required clues?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
0.5 1.0
```

A repeated source fills two positions in the first list. Keeping the first occurrence of each passage frees a place for B and doubles evidence recall here.

Count distinct required passages. Two copies of A still give just one clue.

**Variation**  What happens if k falls to 2?  Neither list contains B, so both score 0.5.

</details>

## Exit question

Which experiment best isolates the effect of reranking in advanced_rag?

- A. Change the query and reranker
- B. Fix candidates, toggle ranking
- C. Double context and change model

<details><summary>Show the answer</summary>

B. Keeping the candidates fixed isolates how the second pass changes the selected set.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1Y-KEqY6KgWhK3c9acjuVJuZbON6cwvPd/view) · [Colab](https://colab.research.google.com/drive/1iDSYG-iGPEjz9cW8U5uINtn3G1SQiugS)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
