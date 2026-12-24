from pathlib import Path
import sys
import numpy as np
import pandas as pd
import sqlite3

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
orders = pd.DataFrame({
    'channel': rng.choice(['Search', 'Email', 'Direct', 'Social'], 5000),
    'amount': rng.gamma(3, 28, 5000).round(2),
    'refunded': rng.binomial(1, .09, 5000)
})
with sqlite3.connect(':memory:') as db:
    orders.to_sql('orders', db, index=False)
    results = pd.read_sql_query('''
        SELECT channel, COUNT(*) AS orders, SUM(amount) AS gross,
               SUM(amount * (1-refunded)) AS net
        FROM orders GROUP BY channel ORDER BY net DESC
    ''', db)
assert results.orders.sum() == len(orders)
assert np.isclose(results.net.sum(), orders.query('refunded == 0').amount.sum())
report(folder, results.channel, results.net, 'Net revenue / USD',
       f'{results.channel.iloc[0]} leads with {results.net.iloc[0]:,.0f} USD after refunds.')
