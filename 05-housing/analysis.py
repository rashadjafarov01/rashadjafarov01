from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
X = pd.DataFrame({'area': rng.integers(35, 200, 1600), 'age': rng.integers(0, 80, 1600),
                  'distance': rng.uniform(0, 25, 1600)})
y = 95000 + 1750*X.area - 650*X.age - 2000*X.distance + rng.normal(0, 24000, len(X))
a, b, c, d = train_test_split(X, y, random_state=42)
errors = [mean_absolute_error(d, np.repeat(c.median(), len(d)))]
for cols in [['age','distance'], list(X)]:
    model = make_pipeline(StandardScaler(), Ridge()).fit(a[cols], c)
    errors.append(mean_absolute_error(d, model.predict(b[cols])))
assert len(d) == 400
report(folder, ['Median', 'Age + distance', 'All features'], errors, 'Mean absolute error / USD',
       f'Adding area reduced mean absolute error by {errors[1]-errors[2]:,.0f} USD per home.')
