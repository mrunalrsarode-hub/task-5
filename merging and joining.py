import pandas as pd

df1 = pd.DataFrame({
    'ID': [1, 2],
    'Name': ['Amit', 'Riya']
})

df2 = pd.DataFrame({
    'ID': [1, 2],
    'Marks': [85, 90]
})

result = pd.merge(df1, df2, on='ID')

print(result)

import pandas as pd

df1 = pd.DataFrame({
    'Name': ['A', 'B']
})

df2 = pd.DataFrame({
    'Name': ['C', 'D']
})

result = pd.concat([df1, df2])

print(result)