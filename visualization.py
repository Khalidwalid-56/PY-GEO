import numpy as np
import pandas as pd
import matplotlib.pyplot as plt





#dates = pd.date_range(start='2025-01-01' ,periods=12 ,freq='M')
#sales = [1,2,5,15,9,4,13,22,33,10,11,12]

#dates,sales

#plt.plot(dates,sales)
#plt.show()


print('******************BAR plot*********************')

#categories=['A','B','C','D']
#values = [15,40,30,20]

#categories,values

#plt.bar(categories,values)
#plt.show()


print('***************pie plot************************')

#y= np.array([15,25,9,35])
#mylables = ['OPPO','IPHONE','XIAWMI','HONOR']

#plt.pie(y , labels=mylables)
#plt.show()

print('***************monthely plot************************')


Dates = pd.date_range(start='2025-01-01' ,periods=12 ,freq='M')
Sales = [1,2,5,15,9,4,13,22,33,10,11,12]

Dates,Sales

plt.figure(figsize=(10,6))
plt.plot(Dates ,Sales, marker= 'o',color='b')
plt.title('Monthly Saledover the year')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)

plt.savefig('Monthly_sales_png', format='png', dpi=300)
plt.show()