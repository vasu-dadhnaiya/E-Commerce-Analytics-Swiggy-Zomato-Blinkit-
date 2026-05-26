import pandas as pd
import numpy as np

#loading the dataset
df = pd.read_csv('Ecommerce_Delivery_Analytics_New.csv')

#checking for missing values
print(df.isnull().sum())

#Create Rating Categor and the colamn name is Rating Category
def rating_category(rating):
    if rating >= 4.0:
        return 'High'
    elif rating >= 2.0:
        return 'Medium'
    else:
        return 'Low'
df['Rating Category'] = df['Service Rating'].apply(rating_category)

#Create Delivery Performance column based on Delivery Time (Minutes)
def delivery_status(x):
    if x <= 20:
        return 'Fast'
    elif x <= 35:
        return 'Average'
    else:
        return 'Slow'

df['Delivery Performance'] = df['Delivery Time (Minutes)'].apply(delivery_status)

print(df.head())
