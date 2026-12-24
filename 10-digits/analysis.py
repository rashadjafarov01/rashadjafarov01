from pathlib import Path
import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
X, y = load_digits(return_X_y=True)
a, b, c, d = train_test_split(X, y, stratify=y, random_state=42)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(a, c)
cm = confusion_matrix(d, model.predict(b))
pd.DataFrame(cm).to_csv(folder/'confusion.csv', index_label='actual')
recall = 100*cm.diagonal()/cm.sum(axis=1)
assert cm.sum() == len(d)
report(folder, range(10), recall, 'Recall by digit / %',
       f'Accuracy was {cm.trace()/len(d):.1%} on {len(d)} images. Digit {recall.argmin()} had the lowest recall ({recall.min():.1f}%).')
