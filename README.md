# Which heartbeats did we miss?

The RNN and LSTM both exceeded 99% accuracy. Only **41 of the 6,006 test windows** had a supraventricular beat as their target. Looking at those 41 predictions changed how I read the headline score.

| Test result | RNN | LSTM |
| --- | ---: | ---: |
| Overall accuracy | 99.10% | 99.42% |
| Normal recall | 99.51% | 99.79% |
| Supraventricular recall | 27/41 · 65.85% | 29/41 · 70.73% |
| Ventricular recall | 296/308 · 96.10% | 297/308 · 96.43% |

The LSTM caught two more supraventricular beats in total. Both networks called 12 of these beats normal. The RNN also called two ventricular. The aggregate counts cannot tell us whether the models missed the same individual beats.

## Reproduce the table

```sh
python3 scores.py
```

[scores.py](scores.py) contains the two confusion matrices from our group experiment. Rows are true classes and columns are predictions. Accuracy divides the trace by the full count. Recall divides a diagonal entry by its row total. Python 3.11+ is sufficient.

## What the split allows us to say

We classified windows of ten beats using eight features per time step from the [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/). The random window split allowed recordings from one patient to contribute to both training and evaluation. I’d split by patient before building windows in a follow-up study.

This release reproduces the evaluation from aggregate counts. It contains no ECG records, patient identifiers or model weights.
