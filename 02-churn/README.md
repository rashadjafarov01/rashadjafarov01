[← Portfolio](../README.md)  /  02  /  Logistic regression

# Customer churn

**Can behavior help rank customers by cancellation risk?**

AUC reached 0.824. The highest-risk decile had 2.93 times the average churn rate.

![Customer churn results](result.svg)



## Method and limits

Synthetic subscription cohort. A stratified 25% holdout tests ranking against chance. AUC measures discrimination, not the business impact of an intervention.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 2`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
