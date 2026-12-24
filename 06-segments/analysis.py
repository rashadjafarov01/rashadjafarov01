from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
df = pd.DataFrame({'days': rng.exponential(40, 900),
                   'orders': rng.poisson(5, 900)+1})
df['spend'] = df.orders * rng.lognormal(4, .45, len(df))
X = StandardScaler().fit_transform(np.log1p(df))
models = {}
for k in range(2, 7):
    labels = KMeans(k, n_init=15, random_state=42).fit_predict(X)
    models[k] = (silhouette_score(X, labels), labels)
best = max(models, key=lambda k: models[k][0])
summary = df.groupby(models[best][1]).agg({'days':'median','orders':'median','spend':'median'})
summary.to_csv(folder/'medians.csv', index_label='cluster', float_format='%.2f')
assert len(summary) == best
report(folder, [f'k = {k}' for k in models], [m[0] for m in models.values()], 'Silhouette score',
       f'{best} groups scored highest ({models[best][0]:.3f}). See medians.csv for group profiles.')
