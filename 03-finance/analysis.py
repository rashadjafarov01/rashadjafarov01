from pathlib import Path
import sys
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
df = pd.DataFrame({'quarter': np.repeat(['Q1','Q2','Q3','Q4'], 3),
                   'month': range(1,13), 'revenue': rng.integers(95, 160, 12),
                   'cost': rng.integers(70, 110, 12), 'plan': [35]*12})
df['surplus'] = df.revenue - df.cost
df['variance'] = df.surplus - df.plan
df.to_csv(folder/'accounts.csv', index=False)
q = df.groupby('quarter').variance.sum()
assert q.sum() == df.revenue.sum()-df.cost.sum()-420
template = (folder/'template.html').read_text()
(folder/'dashboard.html').write_text(template.replace('DATASET', df.to_json(orient='records')))
report(folder, q.index, q.values, 'Operating surplus vs plan / USD thousands',
       f'{q.idxmin()} had the lowest variance ({q.min():+}k USD). Full-year variance was {q.sum():+}k USD.')
