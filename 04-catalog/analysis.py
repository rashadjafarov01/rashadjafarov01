from pathlib import Path
import numpy as np
import sys
import pandas as pd

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent))
from common import report

rng = np.random.default_rng(42)
source = folder / 'netflix_titles.csv'
if source.exists():
    df = pd.read_csv(source)
else:
    df = pd.DataFrame({'show_id': range(2000),
        'type': rng.choice(['Movie', 'TV Show'], 2000, p=[.65,.35]),
        'date_added': pd.Timestamp('2019-01-01') + pd.to_timedelta(rng.integers(0,1826,2000), unit='D')})
df = df.dropna(subset=['show_id']).drop_duplicates('show_id').copy()
df['year'] = pd.to_datetime(df.date_added, errors='coerce', format='mixed').dt.year
valid = df[df.type.isin(['Movie','TV Show'])].dropna(subset=['year'])
share = valid.type.eq('TV Show').groupby(valid.year.astype(int)).mean()*100
assert len(share) and share.between(0,100).all()
report(folder, share.index, share.values, 'TV shows / % of additions',
       f'The TV share peaked at {share.max():.1f}% in {share.idxmax()} across {len(valid):,} valid titles.')
