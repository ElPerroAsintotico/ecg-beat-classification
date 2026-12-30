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

## What went into each decision?

For each record we slid a window forward one beat at a time. The previous nine beats gave context for the tenth, whose label was the target. Each step had eight measurements:

| Signal property | Measurements |
| --- | --- |
| Rhythm | Current and preceding RR intervals, local RR mean, current interval divided by the local mean |
| Beat shape | R-peak amplitude, estimated QRS width and QRS energy |
| After the peak | Mean signal in an ST window |

The PyTorch models took the same `10 × 8` input and fed the final hidden state to a three-class linear layer. Both used one recurrent layer with 32 hidden units. The LSTM gates raised the trainable parameter count from 1,443 to 5,475. We used Adam and cross-entropy.

## What accounts for the accuracy gain?

The extra correct predictions break down into **16 normal, 2 supraventricular and 1 ventricular**. That is 19 additional correct decisions across 6,006 windows. The difference in supraventricular recall looks much larger because its denominator is only 41. One more correct decision in that row is worth about 2.44 percentage points.

## What the split allows us to say

We stratified windows from the [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/) by their final label and held out 20% for testing. We fitted the scaler on the training partition. Consecutive windows still shared nine beats, so very similar sequences could land on opposite sides. I’d split by patient before building windows in a follow-up study.

This release reproduces the evaluation from aggregate counts. It contains no ECG records, patient identifiers or model weights.
