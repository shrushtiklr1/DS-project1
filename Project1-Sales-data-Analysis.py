#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[3]:


# Replace with your dataset
df = pd.read_csv("sales_data.csv")

# Show first 5 rows
df.head()


# In[16]:


# Dataset shape
print("Shape:", df.shape)

# Info
print(df.info())

# Summary statistics
print(df.describe(include="all"))

# Missing values
print(df.isnull().sum())


# In[20]:


# Convert OrderDate to datetime
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df
# Extract Year, Month, Day
df['Year'] = df['OrderDate'].dt.year
df['Month'] = df['OrderDate'].dt.month
df['Day'] = df['OrderDate'].dt.day

# Ensure TotalSales = Quantity * UnitPrice
df['TotalSales'] = df['Quantity'] * df['UnitPrice']
df


# In[7]:


plt.figure(figsize=(8,5))
sns.histplot(df['TotalSales'], bins=50, kde=True)
plt.title("Distribution of Sales")
plt.show()


# In[26]:


plt.figure(figsize=(7,5))
sns.barplot(x='Category', y='TotalSales', data=df, estimator=sum, palette="Set1")
plt.title("Sales by Category")
plt.show()


# In[29]:


monthly_sales = df.groupby(df['OrderDate'].dt.to_period("M"))['TotalSales'].sum()

plt.figure(figsize=(12,6))
monthly_sales.plot(kind="line", marker
                  )
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()


# In[10]:


plt.figure(figsize=(8,5))
sns.barplot(x='Region', y='TotalSales', data=df, estimator=sum, palette="viridis")
plt.title("Sales by Region")
plt.show()


# In[11]:


pivot = df.pivot_table(values='TotalSales', index='Category', columns='Region', aggfunc='sum')

plt.figure(figsize=(10,6))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Sales Heatmap: Category vs Region")
plt.show()


# In[12]:


plt.figure(figsize=(8,5))
sns.scatterplot(x='Quantity', y='TotalSales', data=df, hue='Category')
plt.title("Quantity vs Sales")
plt.show()


# In[13]:


top_products = df.groupby('Product')['TotalSales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=top_products.values, y=top_products.index, palette="coolwarm")
plt.title("Top 10 Best-Selling Products")
plt.show()


# In[15]:


plt.figure(figsize=(8,5))

# Keep only numeric columns
numeric_df = df.select_dtypes(include=['int64', 'float64'])

sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()





