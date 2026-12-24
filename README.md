![Rashad Jafarov · Data Analytics and Data Science](banner.svg)

![Python, SQL, Power BI, pandas and scikit-learn](tools.svg)

I explore questions about customers, revenue and forecasting. One example that interests me is how a business can keep the same number of buyers while losing half of its original customers. [See the nine-order SQL example](retention.sql).

### Selected work

[Quarterly dashboard](03-finance/) · [Customer churn](02-churn/) · [Digit recognition](10-digits/)

### Project index

| Study | Method | Result |
| :--- | :--- | :--- |
| [01 · E-commerce sales](01-retail/) | SQLite | Search leads with 98,371 USD after refunds. |
| [02 · Customer churn](02-churn/) | Logistic regression | AUC reached 0.824. |
| [03 · Financial dashboard](03-finance/) | HTML + pandas | Q3 had the lowest variance (-38k USD). |
| [04 · Netflix catalog analysis](04-catalog/) | pandas | The TV share peaked at 40.2% in 2021 across 2,000 valid titles. |
| [05 · Housing price estimation](05-housing/) | Ridge regression | Adding area reduced mean absolute error by 60,669 USD per home. |
| [06 · Customer segmentation](06-segments/) | K-means | 2 groups scored highest (0.309). |
| [07 · Workforce retention](07-workforce/) | SQLite | Sales had the highest rate, with 68 exits from 298 starting employees. |
| [08 · Historical drawdowns](08-markets/) | Time series | AAPL recorded the deepest drawdown (-79.2%) in March 2003. |
| [09 · Demand forecasting](09-forecast/) | Rolling backtest | Same weekday had the lowest average error at 11.1 orders. |
| [10 · Handwritten digit recognition](10-digits/) | Classification | Accuracy was 97.8% on 450 images. |

**Data and authorship** · These AI-assisted portfolio exercises use simulated data except for historical drawdowns and handwritten digits. The Netflix example uses a simulated schema, not actual Netflix statistics.

### Reproduce the studies

Use Python 3.12 in a fresh virtual environment. After cloning this repository, run the following from its root.

```sh
python -m pip install -r requirements.txt
python run.py
```

Run a single study with `python run.py 3`. The scripts use fixed seeds and local or bundled data. Each study checks its inputs or outputs and regenerates its own chart. The dashboard works offline.
