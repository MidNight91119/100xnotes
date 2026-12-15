# Week 02 · Neural networks from scratch

[All weeks](../../README.md) · [Handwritten notes](Notes.pdf) · [Editable board](Recall.excalidraw) · [Python exercise](practice.py)

**Collection pages 21–32.** References in the board use this week’s own page numbers.

## Reading order

| Page | Lesson | Board frame |
| --- | --- | --- |
| 1 | What does a model learn? | 1 |
| 2 | Why does a neuron bend? | 2 |
| 3 | How wrong is a guess? | 3 |
| 4 | Why one line fails at XOR | 4 |
| 5 | Read the 2–4–1 network | 5 |
| 6 | Trace one forward pass | — |
| 7 | Follow the gradient back | — |
| 8 | How fast does the loss fall? | — |
| 9 | What breaks training? | — |
| 10 | One update in PyTorch | 6 |
| 11 | Check a gradient in NumPy | — |
| 12 | Can you teach XOR back? | — |

The standalone sigmoid exercise complements the XOR notebook. The worked examples in the PDF follow the notebook’s weight reset and distinguish the scaled training derivative from the full mean squared error.

## Check a sigmoid derivative

How closely does a centered slope match the analytic derivative?

Use Python 3 with the standard library. From the week folder run `python3 practice.py`.

<details><summary>Check the result</summary>

```text
0.25 0.25
```

At zero the sigmoid outputs 0.5. Its derivative is the output times one minus the output. Two nearby evaluations give a very similar local slope.

A small change can check the derivative of the specified function. It does not verify every weight.

**Variation**  Which input gives the largest sigmoid slope?  Zero. Its output is 0.5, maximizing p times one minus p.

</details>

## Course sources

[Slide deck](https://drive.google.com/file/d/1wDBIvKpq69d37ki_aoOuiy1grpuWNicR/view) · [Colab](https://colab.research.google.com/drive/1OuJA1KC2IUexv0TXGkkQTTl1B-kJKV-P)

Independent study notes. Source PDF pages are counted from one. Notebook cells are counted from zero, including text cells. Source links may require course access.
