[← Portfolio](../README.md)  /  05  /  Ridge regression

# Housing price estimation

**How much does floor area improve price estimates?**

Adding area reduced mean absolute error by 60,669 USD per home.

![Housing price estimation results](result.svg)



## Method and limits

Simulated home sales. The baseline is the training median. Compare two ridge regressions on the same unseen 25%. Prices are illustrative and unsuitable for appraisal.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 5`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
