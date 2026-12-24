from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
t = np.arange(365)
orders = pd.Series(np.round(125 + .18*t + 32*np.sin(2*np.pi*t/7) + rng.normal(0,10,len(t))))
models = {'Yesterday':orders.shift(), '7-day mean':orders.shift().rolling(7).mean(),
          'Same weekday':orders.shift(7)}
errors = {k:mean_absolute_error(orders.tail(56), v.tail(56)) for k,v in models.items()}
assert all(v.tail(56).notna().all() for v in models.values())
report(folder, list(errors), list(errors.values()), 'Mean absolute error / daily orders',
       f'{min(errors,key=errors.get)} had the lowest average error at {min(errors.values()):.1f} orders.')
