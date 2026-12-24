# Rashad Jafarov
**Data Analytics & Data Science**  ·  `SQL`  `Python`  `Power BI`

I’m interested in what changes behind a headline number. When sales rise, are more customers buying, are existing customers returning, or is each order getting larger?

### Customer analytics  /  01

## Can a business lose half its customers and still look stable?

In this **illustrative retail dataset**, four customers bought something in January and four bought something in February. The total stayed flat, but only **two of the original four** came back.

| Monthly activity | January | February |
| :--- | ---: | ---: |
| Orders | 4 | 5 |
| Unique customers | 4 | 4 |
| Customers from the January group | 4 | 2 |

**50% retention** · A and C returned. E and F replaced B and D in the monthly count. A placed two February orders, so counting orders instead of people would inflate retention to 75%.

[View the SQLite query and sample data →](https://github.com/rashadjafarov01/rashadjafarov01/blob/HEAD/retention.sql)

<details>
<summary>How to reproduce the result</summary>

Copy the full query into SQLite and run it as one statement. The first block contains all nine sample orders. The second keeps one row per customer per month. A left join keeps January customers in the denominator even when they did not return.

Expected output · `january_customers = 4` · `retained = 2` · `retention_pct = 50.0`

</details>

**Next question** · Do B and D come back in March? A single missed month is too little evidence to classify either customer as permanently lost.
