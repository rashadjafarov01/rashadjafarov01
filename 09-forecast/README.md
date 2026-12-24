[← Portfolio](../README.md)  /  09  /  Rolling backtest

# Demand forecasting

**Does weekly seasonality improve next-day forecasts?**

Same weekday had the lowest average error at 11.1 orders.

![Demand forecasting results](result.svg)



## Method and limits

Simulated daily orders with trend, noise and weekly seasonality. Each forecast uses observations available before that day. The last 56 days form a rolling one-step test.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 9`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
