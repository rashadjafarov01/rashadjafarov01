<!-- Portfolio overview | Rashad Jafarov -->
[![Rashad Jafarov — Analytics Portfolio](banner.svg)](https://github.com/rashadjafarov01/demand-forecasting)

**Data analytics · Data development · Applied machine learning**

Portfolio focused on turning data into reproducible analyses: from SQL queries and validation to business metrics, predictive models and data pipelines.

![Python, SQL, Power BI, pandas and scikit-learn](tools.svg)

## Featured work

### Data engineering — [Torrent / BDU Student Appeals](https://github.com/rashadjafarov01/Torrent-project)

A data engineering extension of the [original BDU appeals project](https://github.com/bankkapitalaz/torrent), focused on reliability rather than redesign.

| Data layer | Engineering work |
| :--- | :--- |
| **PostgreSQL** | Relational schema, constraints, indexes, history and analytics views |
| **ETL & quality** | Transactional import, validation, duplicate detection and knowledge-base audit |
| **Analytics** | Lifecycle KPIs, response and resolution times, representative sampling |
| **Verification** | 43 JavaScript tests, including SDK integration, and 7 Python tests passed locally |

[Explore the implementation](https://github.com/rashadjafarov01/Torrent-project) · [Data architecture & migration runbook](https://github.com/rashadjafarov01/Torrent-project/blob/main/docs/DATA_ENGINEERING.md) · [Engineering case study](case-studies/torrent-data-engineering.md)

> AI-assisted extension of an upstream project. Database migration is staged, not enabled in production; live Supabase and browser E2E verification remain outstanding.

### Analytics & modelling

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/rashadjafarov01/customer-churn-prediction"><img width="100%" alt="Customer churn model evaluation" src="https://raw.githubusercontent.com/rashadjafarov01/customer-churn-prediction/main/result.svg"></a>
<strong><a href="https://github.com/rashadjafarov01/customer-churn-prediction">Customer churn prediction</a></strong><br>
Logistic regression · Risk ranking<br>
76 of the highest-risk 100 accounts churned on the simulated holdout.
</td>
<td width="50%" valign="top">
<a href="https://github.com/rashadjafarov01/demand-forecasting"><img width="100%" alt="Demand forecasting backtest" src="https://raw.githubusercontent.com/rashadjafarov01/demand-forecasting/main/result.svg"></a>
<strong><a href="https://github.com/rashadjafarov01/demand-forecasting">Demand forecasting</a></strong><br>
Time series · Rolling backtest<br>
11.1 orders MAE using the same weekday last week on simulated data.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/rashadjafarov01/financial-dashboard"><img width="100%" alt="Financial dashboard results" src="https://raw.githubusercontent.com/rashadjafarov01/financial-dashboard/main/result.svg"></a>
<strong><a href="https://github.com/rashadjafarov01/financial-dashboard">Financial performance dashboard</a></strong><br>
pandas · DAX · Interactive HTML<br>
Quarterly variance and the drivers of a simulated $38k Q3 shortfall.
</td>
<td width="50%" valign="top">
<a href="https://github.com/rashadjafarov01/ecommerce-sales-sql"><img width="100%" alt="E-commerce sales SQL analysis" src="https://raw.githubusercontent.com/rashadjafarov01/ecommerce-sales-sql/main/result.svg"></a>
<strong><a href="https://github.com/rashadjafarov01/ecommerce-sales-sql">E-commerce sales analysis</a></strong><br>
SQLite · Revenue & refunds<br>
Compare channel revenue net of refunds using simulated orders.
</td>
</tr>
</table>

## Explore the portfolio

| Focus | Projects |
| :--- | :--- |
| **Customer & commercial analytics** | [Customer segmentation](https://github.com/rashadjafarov01/customer-segmentation) · [Retention SQL exercise](retention.sql) |
| **Predictive modelling** | [Housing price estimation](https://github.com/rashadjafarov01/housing-price-estimation) · [Handwritten digit recognition](10-digits/) |
| **Financial & time-series analytics** | [Historical market drawdowns](https://github.com/rashadjafarov01/market-drawdowns) |
| **People & media analytics** | [Workforce retention](https://github.com/rashadjafarov01/workforce-analytics) · [Netflix catalog analysis](https://github.com/rashadjafarov01/netflix-catalog-analysis) |

[Full project index · methods, data sources and how to reproduce results](PORTFOLIO.md)

---

**Portfolio transparency:** The studies are AI-assisted. Most use synthetic data; the historical market series and handwriting dataset use real samples. Reported results refer to the documented datasets, not commercial deployments. The Torrent extension preserves upstream attribution and documents its staging limitations.
