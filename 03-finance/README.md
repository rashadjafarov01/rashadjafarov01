[← Portfolio](../README.md)  /  03  /  HTML + pandas

# Financial dashboard

**Which quarters missed the operating plan?**

Q3 had the lowest variance (-38k USD). Full-year variance was -18k USD.

![Financial dashboard results](result.svg)

[Download the dashboard](https://raw.githubusercontent.com/rashadjafarov01/rashadjafarov01/main/03-finance/dashboard.html) and open the saved HTML in a browser. Select a quarter to update all totals. [Source table](accounts.csv) · [Power BI measures](measures.dax)

## Method and limits

Synthetic management accounts in thousands of USD. Open dashboard.html locally to filter quarters. The CSV also supports Power BI import. Operating surplus excludes interest and tax.

## Reproduce

From the repository root after [setup](../README.md#reproduce-the-studies), run `python run.py 3`. This refreshes the chart and finding.txt. The summary above describes the default run.

[Analysis code](analysis.py) · [Chart code](../common.py)
