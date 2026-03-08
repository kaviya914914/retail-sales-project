#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install pandas numpy matplotlib')


# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random


# In[3]:


# Set random seed
np.random.seed(42)

# Lists of data
employees = ["John", "Jane", "Mike", "Alice", "Bob", "Chris", "Eva", "David", "Linda", "Karen"]
departments = ["Electronics", "Clothing", "Home", "Toys", "Books"]
products = ["Laptop", "Phone", "Tablet", "Shirt", "Sofa", "Book", "Toy Car"]
stores = ["NY", "LA", "Chicago", "Houston", "Miami"]

# Create 200 rows of data
data = []
for i in range(1, 201):
    employee = random.choice(employees)
    department = random.choice(departments)
    product = random.choice(products)
    store = random.choice(stores)
    sales = random.choice([np.nan, random.randint(50, 2000)])
    units_sold = random.choice([1, 2, 3, np.nan])
    bonus = random.choice(["10%", "5%", "0%", "none"])
    sale_date = f"2024-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
    data.append([i, employee, department, product, store, sales, units_sold, bonus, sale_date])

# Create DataFrame
df = pd.DataFrame(data, columns=["order_id","employee_name","department","product","store","sales","units_sold","bonus_percent","sale_date"])
df.head()


# In[4]:


# Clean bonus column
df["bonus_percent"] = df["bonus_percent"].replace("none","0")
df["bonus_percent"] = df["bonus_percent"].str.replace("%","").astype(float)

# Fill missing sales/units
df["sales"] = df["sales"].fillna(df["sales"].median())
df["units_sold"] = df["units_sold"].fillna(1)

# Convert sale_date to datetime
df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

df.head()


# In[5]:


# Total revenue and total bonus
df["total_revenue"] = df["sales"] * df["units_sold"]
df["total_bonus"] = df["sales"] * df["bonus_percent"] / 100
df.head()


# In[6]:


# Top products by revenue
top_products = df.groupby("product")["total_revenue"].sum().sort_values(ascending=False).head(5)

# Top employees by revenue
top_employees = df.groupby("employee_name")["total_revenue"].sum().sort_values(ascending=False).head(5)

# Revenue by store
revenue_by_store = df.groupby("store")["total_revenue"].sum()

# Bonus by department
bonus_by_department = df.groupby("department")["total_bonus"].sum()

# Print summaries
print("Top Products:\n", top_products)
print("\nTop Employees:\n", top_employees)
print("\nRevenue by Store:\n", revenue_by_store)
print("\nBonus by Department:\n", bonus_by_department)


# In[7]:


# Revenue by store
revenue_by_store.plot(kind="bar", title="Revenue by Store", ylabel="Revenue")
plt.show()

# Bonus by department
bonus_by_department.plot(kind="pie", title="Bonus by Department", autopct="%1.1f%%")
plt.show()


# In[8]:


def sales_chatbot():
    print("Hello! I am your Retail Sales Assistant 🤖")
    print("Ask: top product / top employee / revenue by store / bonus by department / exit")

    while True:
        q = input("Ask a question: ").lower()

        if "top product" in q:
            print(top_products)
        elif "top employee" in q:
            print(top_employees)
        elif "revenue by store" in q:
            print(revenue_by_store)
        elif "bonus by department" in q:
            print(bonus_by_department)
        elif "exit" in q:
            print("Goodbye! 👋")
            break
        else:
            print("Try: top product / top employee / revenue by store / bonus by department / exit")

# Run chatbot
sales_chatbot()


# In[9]:


df.to_csv("cleaned_retail_sales.csv", index=False)
print("✅ Saved cleaned data as 'cleaned_retail_sales.csv'")


# In[ ]:




