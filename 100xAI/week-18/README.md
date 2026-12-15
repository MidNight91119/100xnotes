# Week 18 · Memory

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 168–176.** References in the board use this week’s own page numbers.

## Reading order

| PDF page and frame | Lesson | Source PDF pages | Notebook cell |
| --- | --- | --- | --- |
| 1 | What changed since last time? | 2-7 | — |
| 2 | What belongs in the prompt? | 9-19 | — |
| 3 | Decide what to write | 21-24, 26-29 | — |
| 4 | When was a fact true? | 30-36 | — |
| 5 | Test memory without replay | 38-42 | — |
| 6 | Fit memory into a voice turn | 48-54 | — |

Page 7 is a standalone exercise. Page 8 collects the six answers and a worked interview question. Page 9 has beginner, intermediate and advanced practice.

## Recover the fact for a date

Which room is valid on the two move dates?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
A B B C
```

Each fact applies from its start day up to the next change. Day 4 belongs only to B and day 9 only to C. The current room cannot answer all four historical questions.

An inclusive end would match two rooms on each move date. Use an exclusive end for adjacent intervals.

**Variation**  What if the second move happens a day later?  Change both 9s in the intervals to 10. The trace becomes A B B B.

</details>

## Exit question

A learner asks where meetings happened before a move. Which record helps most?

- A. Most similar room name
- B. Room with a dated interval
- C. Latest room only

<details><summary>Show the answer</summary>

B. The interval tells you which location was valid on the date in question.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1N2sXXtJcJuLNFO_Uhad0g9B53TQWNlkn/view)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
