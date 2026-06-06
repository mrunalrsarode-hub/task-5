import pandas as pd

dates = pd.to_datetime(['2026-06-01', '2026-06-02'])

print(dates)

import pandas as pd

data = {
    'Date': ['2026-06-01', '2026-06-02', '2026-06-03'],
    'Sales': [100, 200, 150]
}

df = pd.DataFrame(data)

df['Date'] = pd.to_datetime(df['Date'])

df = df.set_index('Date')

print(df.resample('D').sum())