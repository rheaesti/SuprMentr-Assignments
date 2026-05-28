import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "Income": [15, 16, 17, 18, 60, 62, 64, 65, 25, 27, 29, 30],
    "Spending": [39, 40, 41, 42, 80, 82, 83, 85, 20, 22, 25, 27]
}

df = pd.DataFrame(data)

kmeans = KMeans(n_clusters=3, random_state=0)
df['Cluster'] = kmeans.fit_predict(df)

plt.scatter(df['Income'], df['Spending'], c=df['Cluster'])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()

'''
Customer Groups -
1) Low Income - Low Spending
Customers who earn less and spend less.
2) High Income - High Spending
Premium customers who spend a lot → very valuable.
3) Medium Income - Medium Spending
Average customers with balanced behavior.
'''