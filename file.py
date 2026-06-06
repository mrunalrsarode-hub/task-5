import pandas as pd

df = pd.read_csv('data.csv')

print(df)

import pandas as pd

data = {
    'Name': ['A', 'B'],
    'Marks': [80, 90]
}

df = pd.DataFrame(data)

df.to_csv('output.csv')

import pandas as pd

df = pd.read_excel('data.xlsx')

print(df)

import pandas as pd

data = {
    'Name': ['A', 'B'],
    'Marks': [70, 88]
}

df = pd.DataFrame(data)

df.to_excel('output.xlsx')