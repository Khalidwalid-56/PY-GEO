import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns




from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


from mpl_toolkits.mplot3d import Axes3D

from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LinearRegression, Ridge , Lasso
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error ,r2_score
from time import time


import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


 

from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules
import pandas as pd






data ={
    'transaction' : [1,2,3,4,5],
    'items': [
        ['Milk','butter','bread'],
        ['bread','butter'],
        ['Milk','butter','bread','cheese'],
        ['Milk','cheese'],
        ['butter','bread','cheese'],

    ]
}

#create data frame
df = pd.DataFrame(data)

#one hot encoded the itemes
one_best_encoded_df = df['items'].str.join('|').str.get_dummies()

# apply apriori algorithme
frequent_itemsets = apriori (one_best_encoded_df ,min_support=0.2, use_colnames=True)

# generate association rules 
rules = association_rules (frequent_itemsets ,metric="confidence" , min_threshold=0.7)


print("Frequent Itemsets:")
print(frequent_itemsets)
print('\nAssociation Rule:')
print(rules)



# display rules with  antecedents, consequents ,   support and lift
print(rules[['antecedents', 'consequents' ,   'support' , 'lift']])




from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt 



#generat sample data
np.random.seed(42)
x= np.random.randn(1000,2)
y=np.r_[x, np.random.randn(100,2) * 2 + [3,3]]



# Z_ method
def zscore_outliers(x, threshold=3):
    mean = np.mean (x, axis=0)
    std = np.std (x, axis=0)
    z_score= np.abs ((x -mean) / std)

    return np.any(z_score > threshold ,axis=1)

# isolated forest
iso_forest = IsolationForest(contamination=0.1 ,random_state=42)
iso_forest_outliers = iso_forest.fit_predict(x)==-1


# plot results
fig,(ax1 ,ax2)= plt.subplots(1,2 , figsize=(15,6))

ax1.scatter(x[:,0], x[:,1], c=zscore_outliers(x), cmap='viridis')
ax1.set_title('Z_score method')


ax2.scatter(x[:,0], x[:,1], c=iso_forest_outliers , cmap='viridis')
ax2.set_title('Isolation Forest')

plt.show()