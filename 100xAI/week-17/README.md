# Week 17 · Harness, context and evals

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 159–167.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | What the harness controls | 3, 5-10 | [12](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o#scrollTo=EasDqmNBzhhy) |
| 2 | Catch a loop in progress | 6-10 | [19](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o#scrollTo=_Q2HqGPyzhhz) |
| 3 | Find evidence when it matters | 12-15, 17 | [31](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o#scrollTo=iq2B05L5zhh0) |
| 4 | Compress a long conversation | 13, 16-17 | [34](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o#scrollTo=BtK_A9FTzhh1) |
| 5 | Define a successful trial | 19-23, 25 | [45](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o#scrollTo=vIjGiMTGzhh8) |
| 6 | Audit the automated judge | 23-24, 26-27 | [51](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o#scrollTo=4OmntNoKzhh9) |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Two kinds of reliability

How many tasks succeed at least once and how many succeed every time?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
3 1
```

Each row holds three attempts on one task. A single 1 suffices for any, so three tasks qualify. Only the third row has three successes, which is what all requires.

Averaging all attempts hides which tasks were reliable. Apply each check within a task first.

**Variation**  If the final row becomes [1, 1, 1], what changes?  The first count stays at 3 and the second rises to 2.

</details>

## Exit question

What best isolates the effect of a loop reminder on coding tasks?

- A. Change the model and the tasks
- B. Repeat tasks with it on and off
- C. Only count shorter replies

<details><summary>Show the answer</summary>

B. Keep the model and budget fixed. Compare task success and repeated edits under both conditions.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1ZQztsVbbvKAb96Y_idLA34Zp7JcyiteG/view) · [Colab](https://colab.research.google.com/drive/1wiA-AYTetERTicaau3Jy1NAJ7GjMpP2o)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
