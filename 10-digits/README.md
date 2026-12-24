[← Portfolio](https://github.com/rashadjafarov01)  /  10  /  Classification

# Handwritten digit recognition

**Which digits are hardest to recognize?**

Accuracy was 97.8% on 450 images. Digit 8 had the lowest recall (93.0%).

![Handwritten digit recognition results](result.svg)

[Confusion matrix](confusion.csv) · [Dataset notes](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html)

## Method and limits

Real handwritten digits from the UCI optical recognition dataset distributed with scikit-learn. A stratified random split tests images, not unseen writers. Inspect confusion.csv with true labels in rows.

## Reproduce

Use Python 3.12 in a fresh virtual environment. From the 10-digits folder run

```sh
python -m pip install -r requirements.txt
python analysis.py
```

This regenerates the chart and finding.txt. The summary describes the default sample. This portfolio exercise was developed with AI assistance.

[Analysis](analysis.py) · [Chart code](common.py)
