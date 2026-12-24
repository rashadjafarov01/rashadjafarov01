[← Portfolio](../README.md)  /  10  /  Classification

# Handwritten digit recognition

**Which digits are hardest to recognize?**

Accuracy was 97.8% on 450 images. Digit 8 had the lowest recall (93.0%).

![Handwritten digit recognition results](result.svg)

[Confusion matrix](confusion.csv) · [Dataset notes](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html)

## Method and limits

Real handwritten digits from the UCI optical recognition dataset distributed with scikit-learn. A stratified random split tests images, not unseen writers. Inspect confusion.csv with true labels in rows.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 10`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
