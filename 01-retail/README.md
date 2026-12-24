[← Portfolio](../README.md)  /  01  /  SQLite

# E-commerce sales

**Which channel delivers the most revenue after refunds?**

Search leads with 98,371 USD after refunds.

![E-commerce sales results](result.svg)



## Method and limits

Simulated line items. One row represents one order. Refunds reverse the full sale. Compare acquisition costs before increasing spend.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 1`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
