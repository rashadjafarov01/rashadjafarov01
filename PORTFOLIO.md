# Portfolio guide

A reviewer-oriented index of reproducible data projects. Results below are the default study results documented in each repository, not production business outcomes.

| Project | Method | Data origin | Evidence |
| --- | --- | --- | --- |
| [Torrent / BDU appeals](https://github.com/rashadjafarov01/Torrent-project) | PostgreSQL, ETL, data integrity, testing | Upstream application; synthetic integration tests | [Architecture and staging](https://github.com/rashadjafarov01/Torrent-project/blob/main/docs/DATA_ENGINEERING.md) · [Case study](case-studies/torrent-data-engineering.md) |
| [E-commerce sales](https://github.com/rashadjafarov01/ecommerce-sales-sql) | SQLite, aggregations | Synthetic orders | [Analysis](https://github.com/rashadjafarov01/ecommerce-sales-sql/blob/main/analysis.py) |
| [Churn prediction](https://github.com/rashadjafarov01/customer-churn-prediction) | Logistic regression, AUC, holdout | Synthetic subscriptions | [Analysis](https://github.com/rashadjafarov01/customer-churn-prediction/blob/main/analysis.py) |
| [Financial dashboard](https://github.com/rashadjafarov01/financial-dashboard) | pandas, DAX, HTML | Synthetic accounts | [Dashboard](https://github.com/rashadjafarov01/financial-dashboard/blob/main/dashboard.html) · [DAX](https://github.com/rashadjafarov01/financial-dashboard/blob/main/measures.dax) |
| [Netflix catalog](https://github.com/rashadjafarov01/netflix-catalog-analysis) | pandas, date aggregation | Simulated catalog; supports real export | [Analysis](https://github.com/rashadjafarov01/netflix-catalog-analysis/blob/main/analysis.py) |
| [Housing prices](https://github.com/rashadjafarov01/housing-price-estimation) | Ridge regression, MAE | Synthetic property sales | [Analysis](https://github.com/rashadjafarov01/housing-price-estimation/blob/main/analysis.py) |
| [Customer segmentation](https://github.com/rashadjafarov01/customer-segmentation) | K-means, silhouette score | Synthetic retail behavior | [Analysis](https://github.com/rashadjafarov01/customer-segmentation/blob/main/analysis.py) |
| [Workforce retention](https://github.com/rashadjafarov01/workforce-analytics) | SQLite, rate calculation | Synthetic workforce cohort | [Analysis](https://github.com/rashadjafarov01/workforce-analytics/blob/main/analysis.py) |
| [Historical drawdowns](https://github.com/rashadjafarov01/market-drawdowns) | Time series, peak-to-trough drawdown | Historical Matplotlib sample | [Analysis](https://github.com/rashadjafarov01/market-drawdowns/blob/main/analysis.py) |
| [Demand forecasting](https://github.com/rashadjafarov01/demand-forecasting) | Rolling backtest, MAE | Synthetic orders | [Analysis](https://github.com/rashadjafarov01/demand-forecasting/blob/main/analysis.py) |
| [Digit recognition](10-digits/) | Classification, confusion matrix | Real scikit-learn digits sample | [Analysis](10-digits/analysis.py) |

## Reproduction

For the Python studies, follow the repository README to install its dependencies and regenerate the plots. Where included, the `result.svg`, `finding.txt` and tabular outputs provide a reproducible record of the default sample.

For the Torrent extension, use the project documentation and synthetic test suites. SQL migration scripts are staged and require an isolated database before a production cutover.

## Attribution

The studies and Torrent extension were prepared with AI assistance. Original data sources and upstream work are credited in their respective READMEs. Synthetic findings are illustrative, and the historical analyses are not forecasts of future returns.
