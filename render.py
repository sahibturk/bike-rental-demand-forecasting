"""Compile the audited tables into an offline report."""
import json
from pathlib import Path
import pandas as pd

data = {}
for row in pd.read_csv('scores.csv').to_dict('records'):
    folder = Path(row['project'])
    for key in ['audit', 'review']:
        row[key] = pd.read_csv(folder / (key + '.csv')).fillna('').to_dict('records')
    data[row['project']] = row
page = Path('template.html').read_text()
Path('dashboard.html').write_text(page.replace('DATA_HERE', json.dumps(data).replace('<', r'\u003c')))
