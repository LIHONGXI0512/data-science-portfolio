"""Small runnable illustrations of skills from the bonus and weekly exercises."""
import numpy as np
import pandas as pd

values = pd.Series(range(1, 6))
print("Series squared:", values.pow(2).tolist())

customers = pd.DataFrame({"id": [1, 2, 3], "group": ["A", "B", "A"]})
orders = pd.DataFrame({"id": [1, 1, 4], "amount": [28, 16, 41]})
joined = customers.merge(orders, on="id", how="outer", indicator=True)
print(joined.to_string(index=False))

samples = np.array([[3, 7, 4], [2, 8, 6]])
print("Column means:", samples.mean(axis=0))
print("Values greater than 5:", samples[samples > 5])
