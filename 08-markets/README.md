[← Portfolio](../README.md)  /  08  /  Time series

# Historical drawdowns

**How far did each series fall below its previous peak?**

AAPL recorded the deepest drawdown (-79.2%) in March 2003.

![Historical drawdowns results](result.svg)

[Matplotlib data source](https://github.com/matplotlib/matplotlib/blob/v3.10.8/lib/matplotlib/mpl-data/sample_data/Stocks.csv)

## Method and limits

Historical monthly observations from Matplotlib Stocks.csv, sourced from Yahoo Finance. The common window is 2000–2020. Monthly sampling can miss deeper daily troughs. This is a historical exercise.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 8`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
