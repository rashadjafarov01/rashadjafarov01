from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
X = pd.DataFrame({'inactive_days': rng.integers(0, 31, 4000),
                  'tickets': rng.poisson(1, 4000), 'tenure': rng.integers(1, 60, 4000)})
score = -2 + .105*X.inactive_days + .55*X.tickets - .052*X.tenure
y = rng.binomial(1, 1/(1+np.exp(-score)))
a, b, c, d = train_test_split(X, y, stratify=y, test_size=.25, random_state=42)
model = make_pipeline(StandardScaler(), LogisticRegression()).fit(a, c)
prob = model.predict_proba(b)[:, 1]
auc = roc_auc_score(d, prob)
lift = d[np.argsort(prob)[-100:]].mean() / d.mean()
assert 0 <= auc <= 1
report(folder, ['Chance', 'Logistic regression'], [.5, auc], 'Holdout ROC AUC',
       f'AUC reached {auc:.3f}. The highest-risk decile had {lift:.2f} times the average churn rate.')
