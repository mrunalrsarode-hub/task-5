import pandas as pd

data = {
    'Name': ['A', 'B'],
    'Marks': [90, 80]
}

df = pd.DataFrame(data)

df = df.rename(columns={'Marks': 'Score'})

print(df)

import pandas as pd

data = {
    'Name': ['A', 'B', 'C'],
    'Marks': [50, 80, 90]
}

df = pd.DataFrame(data)

print(df[df['Marks'] > 60])