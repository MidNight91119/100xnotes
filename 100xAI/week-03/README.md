# Week 03 · Transformers I

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 33–41.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | How text becomes tokens | 3-9 | [7](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T#scrollTo=WglEUx7adbHG) |
| 2 | Budget a context window | 10-12 | [11](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T#scrollTo=n6YVvy5gdbHG) |
| 3 | From labels to vectors | 13-14, 17-18 | [21](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T#scrollTo=89B8A8TgdbHH) |
| 4 | What nearby vectors tell us | 14-16, 18 | [29](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T#scrollTo=DxJ9H4V1dbHH) |
| 5 | Putting order into a vector | 19-22 | [40](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T#scrollTo=jhAJfZ_TdbHI) |
| 6 | Assemble the model input | 20-24 | [45](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T#scrollTo=P5tfNLV_dbHI) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Train one toy merge

Which pair wins, and how many symbols does the first merge save?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
in 4 11
```

The pair in occurs once in each of the first two words and twice in inning. Its four occurrences do not overlap. Starting with 15 letters, the merge saves four slots.

Count pairs inside each word. A pair spanning two separate words would change the training rule.

**Variation**  What if we append ink to the list?  Five merges now leave 13 symbols from 18 letters.

</details>

## Exit question

A table has 200 token rows of width 16. How many values do five lookups return?

- A. 80
- B. 200
- C. 3200

<details><summary>Show the answer</summary>

A. Each position returns 16 values. The table itself holds 3200.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1TfTlTvVGw9WsXf9V0h_XpG51TYoKwO8F/view) · [Colab](https://colab.research.google.com/drive/13KJpq-2zr3b8NcTiIpwBmHHuhMUWSk1T)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
