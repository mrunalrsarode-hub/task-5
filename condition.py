import pandas as pd

data = {
    'Marks': [40, 70, 90],
    'Age': [18, 20, 22]
}

df = pd.DataFrame(data)

print(df[(df['Marks'] > 50) & (df['Age'] > 19)])

import pandas as pd

data = {
    'Marks': [40, 70, 90],
    'Age': [18, 20, 22]
}

df = pd.DataFrame(data)

print(df[(df['Marks'] > 80) | (df['Age'] < 20)])