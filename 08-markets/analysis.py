from pathlib import Path
import sys
import pandas as pd

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

import matplotlib
source = Path(matplotlib.get_data_path())/'sample_data'/'Stocks.csv'
prices = pd.read_csv(source, comment='#', parse_dates=['Date'], index_col='Date')
prices = prices.loc['2000':'2020', ['IBM','MSFT','AAPL','^GSPC']].dropna()
drawdowns = 100*(prices/prices.cummax()-1)
worst = drawdowns.min().sort_values()
assert (worst <= 0).all() and len(prices) >= 240
ticker = worst.index[0]
report(folder, worst.index, worst.values, 'Largest peak-to-trough change / %',
       f'{ticker} recorded the deepest drawdown ({worst.iloc[0]:.1f}%) in {drawdowns[ticker].idxmin():%B %Y}.')
