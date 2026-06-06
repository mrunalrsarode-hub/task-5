import pandas as pd

data = {
    'Name': ['A', 'B', 'C'],
    'Age': [20, 21, 22]
}

df = pd.DataFrame(data)

print(df['Name'])

import pandas as pd

data = {
    'Name': ['A', 'B', 'C'],
    'Marks': [70, 80, 90]
}

df = pd.DataFrame(data)

print(df.iloc[1])

import pandas as pd

data = {
    'Name': ['A', 'B', 'C'],
    'Marks': [70, 80, 90]
}

df = pd.DataFrame(data)

print(df.loc[0])