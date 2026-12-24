# Experiment 26: Apply Min-Max Scaling and Standardization to numerical data
import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler
data = np.array([[10], [20], [30], [40], [50]])
minmax = MinMaxScaler()
standard = StandardScaler()
print("Min-Max scaled:")
print(minmax.fit_transform(data).ravel())
print("Standardized:")
print(np.round(standard.fit_transform(data).ravel(), 2))
Min-Max scaled:
[0.   0.25 0.5  0.75 1.  ]
Standardized:
[-1.41 -0.71  0.    0.71  1.41]
