import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Marks': [70, 80, 90, 85]
}

df = pd.DataFrame(data)

df.plot()

plt.show()

