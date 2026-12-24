[← Portfolio](../README.md)  /  06  /  K-means

# Customer segmentation

**How many shopper groups are distinguishable?**

2 groups scored highest (0.309). See medians.csv for group profiles.

![Customer segmentation results](result.svg)

[Cluster medians](medians.csv)

## Method and limits

Simulated recency, frequency and total spend. Log scaling reduces skew. Compare silhouette scores on the same sample. Validate cluster stability before targeting campaigns.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 6`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
