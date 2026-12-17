# Edge Audit v0.1.1

**Can a ranking look five times better than baseline without learning a single gene interaction?**

Imagine five genes. One is labeled TF, short for transcription factor. A ranking rule gives every possible connection starting at TF a score of 1 and every other connection 0. It sees no expression data. We mark just two connections, TF → A and TF → B, as reference positives.

## What changes when we change the question?

| Candidate set | Scored | Positive share | Average precision | AP / positive share | Recall |
|---|---:|---:|---:|---:|---:|
| All directed pairs except self-links | 20/20 | 10% | 0.50 | 5× | 100% |
| Only pairs starting at TF | 4/4 | 50% | 0.50 | 1× | 100% |
| All pairs, returning only TF → A | 1/20 | 10% | 0.50 | 5× | 50% |

In the first row, the four top-scoring edges contain both positives. Two out of four gives 50% precision at full recall. In the second row the same four edges are the entire task. Every score is tied. The rule has no ability to tell which targets TF regulates.

The third row deliberately returns one correct edge. Precision among returned edges is perfect, yet the list covers only 5% of candidates and misses half the positives. **Ask which edges were eligible, how many received scores, and which reference was used.** Even identical average precision can hide different failures.

## Reproduce in a clean environment

From this directory on macOS or Linux with CPython 3.13.5 installed, run

```sh
python3.13 -m venv --without-pip .venv
.venv/bin/python -m unittest -v
.venv/bin/python audit.py > actual.json
diff -u expected.json actual.json
```

Expect seven passing tests and no differences. The tests include all 24 strict orderings of four candidates, tied scores, truncated lists and invalid inputs. No downloads, third-party dependencies or randomness. The synthetic graph v0.1 is defined in `demo()` in [audit.py](audit.py).

## Read the metric

At each distinct score, include the entire tied group. Multiply cumulative precision by the increase in recall and sum these products to obtain `retrieved_ap`. Missing scores earn no further recall credit. This convention matters for partial lists. Lift divides this value by the positive share, which is a descriptive baseline. The exact expected AP of a finite random ordering can differ.

This toy reference is complete by construction. In real datasets an unrecorded edge may be unknown. The example cannot establish how a real model performs or infer regulation.

## Sources and reuse

Ihor Kendiukhov, [Evaluation protocol choices dominate reported performance in gene regulatory network benchmarks for single-cell foundation models](https://doi.org/10.1038/s41598-026-81854-7), *Scientific Reports*, published online December 10, 2026. The study examines how evaluation choices affect reported scores. The numbers above come solely from this independent teaching example.

[BEELINE](https://github.com/Murali-group/Beeline) benchmarks network inference algorithms. [scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html) provides average precision for scored examples. Edge Audit isolates the effects of candidate choice and incomplete scoring with a hand-checkable graph. No external data, code or paper figures are included.

Cite this demonstration as Mark Kakembo, *Edge Audit v0.1.1*, Da Vinci’s Poet, 2026, with the commit URL used. Original code and synthetic example are covered by the [MIT license](LICENSE).
