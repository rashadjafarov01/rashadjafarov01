[← Portfolio](../README.md)  /  07  /  SQLite

# Workforce retention

**Where did the largest share of a starting cohort leave?**

Sales had the highest rate, with 68 exits from 298 starting employees.

![Workforce retention results](result.svg)

[Headcount and exits](teams.csv)

## Method and limits

Simulated starting headcount, with no midyear hires. The denominator is the initial team size. This descriptive comparison cannot explain why employees left.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 7`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
