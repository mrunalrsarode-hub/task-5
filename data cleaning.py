import pandas as pd

data = {
    'Name': ['A', None, 'C'],
    'Marks': [70, 80, None]
}

df = pd.DataFrame(data)

print(df.isnull())

import pandas as pd

data = {
    'Name': ['A', None, 'C'],
    'Marks': [70, 80, None]
}

df = pd.DataFrame(data)

print(df.dropna())

import pandas as pd

data = {
    'Name': ['A', None, 'C'],
    'Marks': [70, 80, None]
}

df = pd.DataFrame(data)

print(df.fillna(0))