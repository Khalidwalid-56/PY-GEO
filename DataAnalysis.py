import numpy as np
import pandas as pd

import polars as pl



zeros_array = np.zeros((2,3))
ones_array = np.ones((2,3))
full_array = np.full((2,3),7)
identity_matrix= np.eye(3)
empty_array = np.empty((2,3))

sequence_array = np.arange(0,10,4)
linspace_array = np.linspace(0,1,5)

print("zeros array:\n", zeros_array)
print("\n ones array:\n", ones_array)
print("\nfull array (7s):\n", full_array)
print("\n empty array:\n", empty_array)
print("\n identity array:\n", identity_matrix)
print("\n sequens array:\n", sequence_array)
print("\n linspace array:\n", linspace_array)


#data = np.loadtxt('data.csv', delimiter=',')
#print("loaded data:\n",data)


print("******************")

sample_data = np.random.rand(5,4)
np.savetxt('sample_data.csv',sample_data , delimiter=',',fmt='%.2f')

loaded_data = np.loadtxt('sample_data.csv', delimiter=',')
print("loaded data from CSV:\n",loaded_data)


print("******************")


arr = np.array ([10,20,30,40])
print("origenal array:",arr)

print("element at indix 1:", arr[1])

print( "slice from 1 to 3:",arr[1:4])

arr_slice = arr [0:4]
arr_slice[0]=90
print("\n modifide arr to slice:", arr_slice)
print("array after slice modified:",arr)


print("******************")

a= np.array([1,2,3,4])
b= np.array([2,4,6,8])

print("+:", a+b)
print("*:", a*b)
print("-:", a-b)

print("\n scalar +:", a+10)
print("\n scalar  *:", b*10)

a= np.array(([1],[2],[3]))
b= np.array([4,5,6])
print("\n broadcasting multiplacation:", a*b)


print("******************")

np.random.seed(43)

#[0---1]
random_array_uniform  = np.random.rand(5)
print("uni random:", random_array_uniform)
#[to 1]
random_array_normal = np.random.randn(5)
print("nor random:", random_array_normal)
#[ints 0---1]
random_ints = np.random.randint(1,43 ,size=5)
print("ran random:", random_ints)


print("******************")


array = np.arange (12)
print("\noriginale array", array)

resharped_araay = array.reshape (3,4)
print("\n Reshaped to 3*4: \n " ,resharped_araay )

resharped_araay_3d = array.reshape (2,2,3)
print("\n Reshaped to 2*2*3: \n " ,resharped_araay_3d )

flattend_araay = resharped_araay.flatten ()
print("\n Flattend array: " , flattend_araay )


print("******************")

array1 =np.array ([[1,2],[3,4]])
array2 =np.array ([[5,6],[7,8]])

v_stacked= np.vstack((array1,array2))
print("\n vertecale stack array:", v_stacked)


h_stacked= np.hstack((array1,array2))
print("\n horazantel stack array:", h_stacked)



split_array= np.hsplit(h_stacked,2)
print("\n Split array:", split_array)


print("*********PANDAS*********")



print(pd.__version__)

data = [10,20,30,40]
index = ['a','b','c','d']

series = pd.Series(data,index=index)
print("\n series with custom index:", series)

print("*********PANDAS*********")


data_dict = {'name': ['asmaa','khaled','omar'],
             'age':[20,21,22],
             'salary': [20000,15000,12000]

}
data_frame =pd.DataFrame (data_dict)
print('\n data frame from dict:', data_frame)


print("*********PANDAS*********")


data_list =[ {'name':'galal',  'age': 30 ,   'salary':5000},
            {'name':'asmaa',  'age': 20 ,   'salary':10000}

]
data_frame_list = pd.DataFrame(data_list)
print("\n Data frame from list : " , data_frame_list)


print("*********PANDAS*********")


df_sample = pd.DataFrame ({
    'a':['foo','bar','foo'],
    'b': ['one',2,'three'],
    'c': np.random.randn(3),
    'd': np.random.randn(3)

})
print("\n oredinale data frame :", df_sample)


df_pivot = df_sample.pivot (index = 'a' , columns= 'b', values= 'c')
print('\n data frame pivot :', df_pivot)


print("*********PANDAS*********")


import polars as pl


data ={'colum_1': [1,2,3], 'colum_2': [4,5,6]}

data_frame_polars = pl.DataFrame(data)
data_frame_pandas = pd.DataFrame(data)

print('\n polars data frameb :', data_frame_polars)
print('\n pandas data frameb :', data_frame_pandas)