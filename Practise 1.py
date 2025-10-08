#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd

# Load a dataset (replace with your CSV path or use online dataset)
# Example: create a simple DataFrame for demo
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "City": ["NY", "LA", "Chicago", "Houston"]
}
df = pd.DataFrame(data)

print("DataFrame:\n", df)
print("\nFirst 2 rows:\n", df.head(2))
print("\nInfo:")
print(df.info())
print("\nDescribe:")
print(df.describe(include='all'))
print("Group by City (average age):\n", df.groupby('City')['Age'].mean())

# In[3]:


# Exercise 1
data = {
    "Product": ["Apple", "Banana", "Mango", "Orange", "Grapes"],
    "Price": [100, 40, 60, 80, 120],
    "Quantity": [5, 10, 7, 8, 4]
}
df_products = pd.DataFrame(data)
print(df_products)
print("Names column:\n", df['Name'])
print("\nFilter Age > 30:\n", df[df['Age'] > 30])
# Exercise 2:Filter rows 
print(df_products['Product'])
print(df_products[df_products['Price'] > 80])
# Exercise 3: Group products by Price and find the total Quantity for each unique price.
print(df_products.groupby('Price')['Quantity'].sum())


# In[4]:


# Example DataFrame with missing values
df_missing = pd.DataFrame({
    "Name": ["Alice", "Bob", None, "David"],
    "Age": [25, None, 35, 40]
})
print("Before cleaning:\n", df_missing)
print("\nMissing values count:\n", df_missing.isnull().sum())

# Fill missing ages with mean age
df_missing['Age'] = df_missing['Age'].fillna(df_missing['Age'].mean())
# Drop rows where Name is missing
df_missing = df_missing.dropna(subset=['Name'])
print("\nAfter cleaning:\n", df_missing)


# In[ ]:




