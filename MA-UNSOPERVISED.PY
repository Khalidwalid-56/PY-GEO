import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs




#Generate sample data

X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)


             #Perform K-Means clustering

kmeans =KMeans( n_clusters= 4, random_state=0)
kmeans.fit(X)

#Plot the results

plt.scatter(X[:, 0], X[:, 1], c=kmeans.labels_ , cmap='viridis')

plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], marker='x',   s=200    ,linewidths=3 , color= 'r')

plt.title('K-Means Clustering')

plt.show()



print('**************************************************************')


from scipy.cluster.hierarchy import dendrogram ,linkage



#Perform hierarchical clustering

linked =linkage (X, 'ward')

#Plot dendrogram

plt.figure (figsize= (10,8))
dendrogram(linked)

plt.title('Hierarchical clustering Gendrogram')
plt.xlabel('sample index')
plt.ylabel('distance')
plt.show()



print('**************************************************************')



from sklearn.cluster import DBSCAN

#Perform DBSCAN clustering

dbscan = DBSCAN(eps=0.3 , min_samples=5)
dbscan_labels = dbscan.fit_predict(X)

#Plot the result

plt.scatter(X[:, 0], X[:, 1], c=dbscan_labels, cmap='viridis')
plt.title('DBSCAN Clustering')

plt.show()