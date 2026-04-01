import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(50)
y = -x + np.random.normal(0, 0.1, 50)

cluster_x = np.random.rand(10) * 0.1 + 0.7  # Cluster around x ~ 0.7
cluster_y = -cluster_x + np.random.normal(0, 0.02, 10)  # Tight cluster
x = np.append(x, cluster_x)
y = np.append(y, cluster_y)

x = np.append(x, [0.2, 0.9])
y = np.append(y, [2, -1.5])  # Two obvious outliers

plt.scatter(x, y, color='blue', label='Data points')
plt.xlabel('X values')
plt.ylabel('Y values')
plt.title('Scatter plot: Negative correlation with cluster and outliers')
plt.legend()
plt.show()