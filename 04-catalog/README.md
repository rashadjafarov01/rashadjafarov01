[← Portfolio](../README.md)  /  04  /  pandas

# Netflix catalog analysis

**How does the mix of newly added titles change over time?**

The TV share peaked at 40.2% in 2021 across 2,000 valid titles.

![Netflix catalog analysis results](result.svg)



## Method and limits

The default sample simulates the Netflix titles schema. To analyze a real export, supply netflix_titles.csv in this folder with show_id, type and date_added. Counts represent additions, not audience demand.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 4`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
