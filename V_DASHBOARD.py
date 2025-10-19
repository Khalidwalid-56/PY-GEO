import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots





#CALL     CALLLL    CALLL

#date = np.random.rand(100)*100
#sales= 2* date + np.random.normal(0, 1, 2,3,4)



np.random.seed(42)

# 12 شهر من أول 2025-01
date = pd.date_range(start='2025-01-01', periods=12, freq='M')

# مبيعات عشوائية (حول ل 0 مع انحراف معياري 50)

sales = np.random.normal(loc=0, scale=50, size=12)



fig =make_subplots (rows=1 ,cols= 3 , subplot_titles=('Line Plot' , 'Scatter Plot' , 'Bar Plot'))




#line plot


fig.add_trace(go.Scatter(x=date, y=sales,  mode='lines+markers', name='Sales'),row=1,col=1)



#Scatter spot
advertisting_budget= np.random.rand(100)*100
fig.add_trace(go.Scatter(x=advertisting_budget ,y=sales, mode='markers', name='AD budget vs Sales'), row=1 ,col=2)




# BAR spot
categories = ['A','B','C','D']
sales_per_categories= [150,250,200,300]
fig.add_trace(go.Bar(x=categories , y=sales_per_categories,  name='Sales per categories') , row=1 ,col=3)



fig.update_layout(title= 'Interactive Dashboard Example',height=500)
fig.show()