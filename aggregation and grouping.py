import pandas as pd

data = {
    'Department': ['IT', 'HR', 'IT', 'HR'],
    'Salary': [50000, 40000, 60000, 45000]
}

df = pd.DataFrame(data)

print(df.groupby('Department').sum())

import pandas as pd

data = {
    'Marks': [70, 80, 90]
}

df = pd.DataFrame(data)

print(df.mean())

import pandas as pd

data = {
    'Name': ['A', 'B', 'C']
}

df = pd.DataFrame(data)

print(df.count())